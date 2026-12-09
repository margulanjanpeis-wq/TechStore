"""TechStore апталық деректерін оқуға арналған жинаушы."""
import argparse
import json
import subprocess
from collections import Counter
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from time import perf_counter
from urllib.error import URLError
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
OWNER = "margulanjanpeis-wq"
REPO = f"{OWNER}/TechStore"
TZ = timezone(timedelta(hours=5))
STATES = ("Backlog", "Ready", "In Progress", "In Review", "Blocked", "Done")
LIMITS = {"Ready": 10, "In Progress": 3, "In Review": 2, "Blocked": 2}


def run(*args):
    result = subprocess.run(args, capture_output=True, encoding="utf-8", check=False)
    if result.returncode:
        raise SystemExit(f"{args[0]} сұрауы орындалмады. Қосылым мен авторизацияны тексеріңіз.")
    return result.stdout


def pages(path, field=None):
    raw = run("gh", "api", "--paginate", "--slurp", path)
    return [item for page in json.loads(raw) for item in (page[field] if field else page)]


def in_period(value, start, end):
    return bool(value and start <= datetime.fromisoformat(value) < end)


def project_snapshot():
    payload = json.loads(run("gh", "project", "item-list", "2", "--owner", OWNER,
                             "--limit", "1000", "--format", "json"))
    if len(payload["items"]) != payload["totalCount"]:
        raise SystemExit("Тақта дерегі толық жүктелмеді.")
    rows = []
    for item in payload["items"]:
        content = item.get("content") or {}
        rows.append(dict(id=item["id"], number=content.get("number"),
                         url=content.get("url"), title=item.get("title"),
                         type=content.get("type"), status=item.get("status") or "N/A"))
    counts = Counter(row["status"] for row in rows)
    return dict(at=datetime.now(TZ).isoformat(), historical_statuses=None,
                counts={**dict.fromkeys(STATES, 0), **counts}, items=rows,
                wip_documented=LIMITS, wip_enforcement=None)


def collect(day, output_dir):
    timer = perf_counter()
    start = datetime.combine(day, time(), TZ)
    end = start + timedelta(days=7)
    if day.weekday() != 0 or end > datetime.now(TZ):
        raise SystemExit("Аяқталған аптаның дүйсенбісін енгізіңіз.")
    base = f"repos/{REPO}"
    head = run("gh", "api", f"{base}/commits/main", "--jq", ".sha").strip()
    commits = pages(f"{base}/commits?sha={head}&since={start.astimezone(timezone.utc).isoformat()}&until={end.astimezone(timezone.utc).isoformat()}&per_page=100")
    all_issues = pages(f"{base}/issues?state=all&per_page=100")
    events = pages(f"{base}/issues/events?per_page=100")
    prs = pages(f"{base}/pulls?state=all&per_page=100")
    ci = pages(f"{base}/actions/runs?per_page=100", "workflow_runs")
    deploy = pages(f"{base}/deployments?per_page=100")
    try:
        with urlopen("http://127.0.0.1:8090/job/TechStore-Lab10-Pipeline/api/json?tree=builds[number,result,timestamp,url]", timeout=4) as response:
            jenkins = json.load(response)["builds"]
        for build in jenkins:
            build["at"] = datetime.fromtimestamp(build["timestamp"]/1000, timezone.utc).isoformat()
    except (URLError, TimeoutError, ValueError, KeyError):
        jenkins = None
    board = project_snapshot()
    issues = {i["number"]: dict(number=i["number"], title=i["title"], url=i["html_url"],
                                state=i["state"]) for i in all_issues if "pull_request" not in i}
    recorded = json.loads(run("git", "show", "HEAD:docs/project-management/lab10/deployment-log.json"))
    board["open_work"] = [q for q in issues.values() if q["state"] == "open"]
    board["open_risks"] = [q for q in board["open_work"] if q["title"].startswith(("R07:", "R21:", "R22:"))]
    data = dict(start=start.isoformat(), end_exclusive=end.isoformat(), timezone="UTC+05:00",
                collected_at=datetime.now(TZ).isoformat(), remote_main=head, board=board,
                commits=[dict(sha=c["sha"], summary=c["commit"]["message"].splitlines()[0],
                              url=c["html_url"], at=c["commit"]["committer"]["date"])
                         for c in commits if in_period(c["commit"]["committer"]["date"], start, end)],
                opened=[dict(**issues[i["number"]], at=i["created_at"]) for i in all_issues
                        if i["number"] in issues and in_period(i["created_at"], start, end)],
                closed=[dict(**issues[e["issue"]["number"]], at=e["created_at"], event_id=e["id"])
                        for e in events if e["event"]=="closed" and e["issue"]["number"] in issues
                        and in_period(e["created_at"], start, end)],
                pull_requests=[dict(number=p["number"], title=p["title"], url=p["html_url"],
                                    opened_at=p["created_at"], closed_at=p["closed_at"], merged_at=p["merged_at"])
                               for p in prs if any(in_period(p[k], start, end)
                                                   for k in ("created_at","closed_at","merged_at"))],
                github_ci=[dict(id=r["id"], url=r["html_url"], status=r["status"], conclusion=r["conclusion"])
                           for r in ci if in_period(r["created_at"], start, end)],
                github_deployments=[dict(id=r["id"], sha=r["sha"], environment=r["environment"])
                                    for r in deploy if in_period(r["created_at"], start, end)],
                lab10_deployments=[e for e in recorded if in_period(e["started"], start, end)],
                lab10_published_evidence=recorded, jenkins_observed=jenkins,
                jenkins_ci=None if jenkins is None else [r for r in jenkins if in_period(r["at"], start, end)])
    data["counts"] = {key: len(data[key]) for key in ("commits","opened","closed","pull_requests",
                      "github_ci","github_deployments","lab10_deployments")
                     if data[key] is not None}
    data["counts"]["jenkins_ci"] = None if jenkins is None else len(data["jenkins_ci"])
    data["collection_seconds"] = round(perf_counter()-timer, 3)
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / f"{day}.json"
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(target.name, data["counts"], data["collection_seconds"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=date.fromisoformat)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "reports")
    args = parser.parse_args()
    collect(args.start, args.output_dir)
