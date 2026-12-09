"""Есеп фактілерін Python шығарады; модель тек ұсыныс кодын таңдайды."""
import argparse
import json
from pathlib import Path
from time import perf_counter
from urllib.error import URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
MODEL = "qwen2.5:1.5b"
CHOICES = {"risks": "Ашық тәуекелдерді жауаптылармен қайта қарау.",
           "blocked": "Тақтадағы бұғатталған жұмыстардың кедергілерін талқылау.",
           "backlog": "Бэклогтағы жұмыстардың басымдығын қайта қарау.",
           "none": "Дерек қолжетімсіз."}


def ollama(path, payload=None):
    request = Request("http://127.0.0.1:11434/api/" + path,
                      data=json.dumps(payload).encode() if payload else None,
                      headers={"Content-Type": "application/json"})
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def render(data, recommendation, used_ai):
    board = data["board"]
    n = data["counts"]
    lines = ["# Апталық статус-есеп — DRAFT", "",
             f"Кезең: {data['start']} — {data['end_exclusive']} (соңы кірмейді).",
             "", "## Атқарылған жұмыстар", "",
             f"Commit: {n['commits']}. Ашылған Issue: {n['opened']}. Жабу оқиғасы: {n['closed']}. PR: {n['pull_requests']}."]
    lines += [f"- [{x['sha'][:8]}]({x['url']}) — {x['summary']}" for x in data["commits"]]
    lines += [f"- Ашылған [#{x['number']}]({x['url']}) — {x['title']}" for x in data["opened"]]
    lines += [f"- PR [#{x['number']}]({x['url']}) — {x['title']}" for x in data["pull_requests"]]
    lines += ["", "## Аяқталған тапсырмалар", ""]
    lines += [f"- [#{x['number']}]({x['url']}) — {x['title']}; жабылды {x['at']}."
              for x in data["closed"]] or ["Кезеңде Issue жабу оқиғасы табылмады."]
    lines += ["", "## Қазіргі жағдай", "",
              f"Тақта қимасы: {board['at']}. Кезең ішіндегі тарихи күй: N/A.",
              ", ".join(f"{k}: {v}" for k,v in board["counts"].items()) + ".",
              f"Құжаттағы WIP: {board['wip_documented']}. Тақтада шектеудің орындалуы: N/A.",
              f"GitHub Actions CI: {n['github_ci']}. GitHub deployment жазбасы: {n['github_deployments']}.",
              f"Lab10 журналындағы кезеңдік орналастыру: {n['lab10_deployments']}.",
              f"Jenkins кезеңдік CI жазбалары: {n['jenkins_ci'] if data['jenkins_ci'] is not None else 'N/A'}.",
              "", "## Ашық тәуекелдер", ""]
    lines += [f"- [#{x['number']}]({x['url']}) — {x['title']}." for x in board["open_risks"]] or ["Дерек қолжетімсіз."]
    lines += ["", "## Кедергілер", "", f"Қазіргі тақтада Blocked: {board['counts']['Blocked']}.",
              "Өткен кезеңдегі кедергілер: дерек қолжетімсіз.",
              "", "## Келесі кезеңге ұсыныс", "", CHOICES[recommendation], "",
              ("Жоба ЖИ көмегімен дайындалды. Фактілерді Python шығарды, ЖИ ұсыныс кодын таңдады."
               if used_ai else "ЖИ қолданылмады. Жоба детерминистік Python шаблонымен дайындалды."),
              "Адамның қолмен тексеруі күтілуде."]
    return "\n".join(lines) + "\n"


def generate(path):
    timer = perf_counter()
    data = json.loads(path.read_text(encoding="utf-8"))
    for key, count in data["counts"].items():
        if data[key] is not None and len(data[key]) != count:
            raise SystemExit("Есептегі сан дерек жолдарына сәйкес емес.")
    board = data["board"]
    available = ["none"]
    for key, count in (("risks", len(board["open_risks"])), ("blocked", board["counts"]["Blocked"]),
                       ("backlog", board["counts"]["Backlog"])):
        if count:
            available.append(key)
    choice = available[1] if len(available)>1 else "none"
    prompt = (ROOT / "prompt.md").read_text(encoding="utf-8").strip()
    schema = dict(type="object", properties={"recommendation": {"type":"string", "enum":available}},
                  required=["recommendation"], additionalProperties=False)
    raw, error, version, digest = None, None, None, None
    try:
        version = ollama("version")["version"]
        digest = next(row["digest"] for row in ollama("tags")["models"] if row["name"]==MODEL)
        response = ollama("chat", dict(model=MODEL, stream=False, format=schema,
                          options=dict(temperature=0, num_ctx=2048, num_gpu=0, num_predict=30),
                          messages=[dict(role="system",content=prompt),
                                    dict(role="user",content=json.dumps({"available":available}))]))
        raw = response["message"]["content"]
        picked = json.loads(raw)
        if not isinstance(picked, dict) or set(picked)!={"recommendation"} or picked["recommendation"] not in available:
            raise ValueError("schema")
        if picked["recommendation"] == "none" and len(available) > 1:
            raise ValueError("available recommendation omitted")
        choice = picked["recommendation"]
    except (URLError, TimeoutError, ValueError, KeyError, StopIteration) as exc:
        error = type(exc).__name__
    output = path.with_suffix(".md")
    output.write_text(render(data, choice, error is None), encoding="utf-8")
    receipts = dict(model=MODEL, version=version, digest=digest, temperature=0, available=available,
                    raw=raw, rendered_choice=choice, fallback=error, seconds=round(perf_counter()-timer,3))
    path.with_suffix(".generation.json").write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(output.name, receipts)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("data",type=Path)
    generate(parser.parse_args().data)
