"""Lab10 орналастыру оқиғаларын тіркеу және тексерілген журналды есептеу."""
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean

LAB = Path(__file__).resolve().parent


def save(path, data):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temporary.replace(path)


def record(status):
    env = os.environ
    path = Path(f"lab10-event-{env['BUILD_NUMBER']}.json")
    now = datetime.now(timezone.utc).isoformat()
    if status == "started":
        event = {
            "environment": "lab10-test",
            "job": env["JOB_NAME"],
            "build_number": int(env["BUILD_NUMBER"]),
            "commit": env["RELEASE"],
            "commit_time": env["COMMIT_TIME"],
            "started": now,
        }
    else:
        event = json.loads(path.read_text(encoding="utf-8"))
    if status == "recovered":
        event["recovered"] = now
    else:
        event["status"] = status
        event[status] = now
    save(path, event)


def hours(start, end):
    seconds = (datetime.fromisoformat(end) - datetime.fromisoformat(start)).total_seconds()
    if seconds < 0:
        raise ValueError("Уақыт белгілерінің реті қате")
    return seconds / 3600


def calculate(events):
    if len({(e["job"], e["build_number"]) for e in events}) != len(events):
        raise ValueError("Журналда қайталанған іске қосу бар")
    if any(e["environment"] != "lab10-test" for e in events):
        raise ValueError("Орналастыру ортасы қате")
    good = [e for e in events if e["status"] == "success"]
    bad = [e for e in events if e["status"] == "failed"]
    lead = [hours(e["commit_time"], e["success"]) for e in good]
    recovery = [60 * hours(e["failed"], e["recovered"]) for e in bad if "recovered" in e]
    # Жиілік үшін толық бақыланған уақыт аралығы қажет.
    return {
        "deployments": len(events),
        "deployment_frequency_per_week": "N/A",
        "mean_lead_time_hours": round(mean(lead), 4) if lead else "N/A",
        "change_failure_rate_pct": round(100 * len(bad) / len(events), 2)
        if events and len(good) + len(bad) == len(events) else "N/A",
        "mean_recovery_minutes": round(mean(recovery), 3) if recovery else "N/A",
    }


if __name__ == "__main__":
    if sys.argv[1:2] == ["record"]:
        record(sys.argv[2])
    else:
        events = json.loads((LAB / "deployment-log.json").read_text(encoding="utf-8"))
        results = calculate(events)
        if len(sys.argv) == 3:
            start, end = sys.argv[1:]
            duration = hours(start, end)
            if duration <= 0:
                raise ValueError("Бақылау аралығы нөлден үлкен болуы керек")
            in_window = [e for e in events if e["status"] == "success"
                         and datetime.fromisoformat(start) <= datetime.fromisoformat(e["success"])
                         < datetime.fromisoformat(end)]
            results.update(window_start=start, window_end=end,
                           deployment_frequency_per_week=round(len(in_window) * 168 / duration, 4))
        save(LAB / "dora-metrics-results.json", results)
