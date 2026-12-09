"""GitHub қимасын оқып, WSJF және жергілікті HTML дашборд шығарады."""
import csv
import json
import subprocess
from collections import Counter
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from html import escape
from pathlib import Path

D = Path(__file__).resolve().parent
ISSUES = "https://github.com/margulanjanpeis-wq/TechStore/issues/"
PROJECT = "https://github.com/users/margulanjanpeis-wq/projects/2/views/1"
SCALE = {1, 2, 3, 5, 8, 13, 21}
PORTFOLIO = [
    ("Құпия және TLS кілттерін қорғау", [18], 13, 21, 21, 3, "Сенім мен TLS үздіксіздігі; ашық тәуекел шұғыл; кілт таралуын тоқтату; бір кілтті ауыстыру және тексеру"),
    ("API тәуелділіктеріндегі осалдықтарды жою", [16, 17], 13, 21, 21, 5, "Авторизация мен API қорғанысы; ашық тәуекел шұғыл; әсерді азайтады; екі тәуелділік пен регрессия"),
    ("100 VU кезінде API кідірісін азайту", [25], 21, 13, 13, 8, "Каталог сұранысына тікелей әсер; релиз алдында шек бұзылған; жүктеме тәуекелін азайтады; профильдеу мен қайта сынау"),
    ("Каталогтың алғашқы ашылуын жеделдету", [26], 13, 13, 8, 8, "Тауарды тез көрсету; релиз шегі бұзылған; сатып алушы кідірісін азайтады; frontend пен API өлшемі керек"),
    ("Jenkins журнал жазушысының регрессиясын тексеру", [22], 5, 5, 8, 5, "Жеткізу тұрақтылығы; бұрын бір жинақ тоқтаған; қайталануды ерте табады; екі сценарий мен CI"),
    ("Jenkins журнал өрістерін құрастырудан бұрын тексеру", [23], 5, 3, 8, 5, "Босқа құрастыруды қысқартады; қазір workaround бар; нақты ерте қате; конвейер мен теріс сынақ"),
    ("PostgreSQL резерві мен қалпына келтіруді сынау", [], 8, 5, 13, 13, "Деректі сақтау; тексерілген RPO/RTO жоқ; жоғалту қаупін азайтады; оқшау қалпына келтіру және тайминг"),
    ("Сатылым каталогының дерек сапасын жақсарту", [], 8, 3, 5, 8, "Іздеу мен сүзгі сапасы; шұғыл ақау расталмаған; қате карточкалар азаяды; бірнеше өріс пен іріктеме аудиті"),
    ("Мобильді сатып алу жолын кеңейтілген тексеру", [], 8, 3, 5, 13, "Мобильді сатып алу қамтуы; тіркелу түзетілді; UAT олқылығын азайтады; бірнеше құрылғы мен толық жол"),
    ("TechStore AI Shopping Assistant зерттеу пилоты", [], 13, 1, 5, 21, "Тауар таңдауға ықтимал пайда; ADR релизге бөгет; каталогқа сүйенген ұсынысты тексереді; бірнеше қабат және бөлек eval"),
]


def gh(*args):
    output = subprocess.run(["gh", *args], capture_output=True, encoding="utf-8")
    if output.returncode:
        raise SystemExit("GitHub дерегін оқу сәтсіз.")
    return json.loads(output.stdout)


def table(headers, rows):
    def row(tag, fields):
        return "<tr>" + "".join(f"<{tag}>{escape(str(v))}</{tag}>" for v in fields) + "</tr>"
    return "<table><thead>" + row("th", headers) + "</thead><tbody>" + "".join(row("td", r) for r in rows) + "</tbody></table>"


def build():
    stamp = datetime.now(timezone(timedelta(hours=5))).isoformat(timespec="seconds")
    repo = "repos/margulanjanpeis-wq/TechStore"
    pages = gh("api", "--paginate", "--slurp", f"{repo}/issues?state=all&per_page=100")
    issues = {i["number"]: i for page in pages for i in page if "pull_request" not in i}
    board = gh("project", "item-list", "2", "--owner", "margulanjanpeis-wq", "--limit", "1000", "--format", "json")
    assert len(board["items"]) == board["totalCount"]
    count = Counter(item.get("status") or "N/A" for item in board["items"])
    state = Counter(i["state"] for i in issues.values())
    portfolio = []
    for title, numbers, bv, tc, rr, size, rationale in PORTFOLIO:
        assert {bv, tc, rr, size} <= SCALE
        cod = bv + tc + rr
        refs = ", ".join(f"#{n} ({'ашық' if issues[n]['state']=='open' else 'жабық'})" for n in numbers) or "Жаңа ұсыныс"
        portfolio.append((Fraction(cod,size), tc, rr, title, refs, bv, cod, size, rationale))
    portfolio.sort(key=lambda r: (-r[0], -r[1], -r[2], r[3]))
    rows = [(rank,title,refs,bv,tc,rr,cod,size,f"{float(score):.4f}",rationale)
            for rank,(score,tc,rr,title,refs,bv,cod,size,rationale) in enumerate(portfolio,1)]
    assert len(rows)==10 and all(r[6]==sum(r[3:6]) and abs(float(r[8])-r[6]/r[7])<0.000051 for r in rows)
    heads = ("Rank","Бастама","Дәлел","BV","TC","RR","CoD","Job Size","WSJF","Негіздеме: BV; TC; RR; Job Size")
    with (D/"wsjf-portfolio.csv").open("w",encoding="utf-8-sig",newline="") as f:
        out=csv.writer(f)
        out.writerow(heads)
        out.writerows(rows)
    md = [f"# WSJF портфелі\n\nGitHub қимасы — {stamp}. Бағалар салыстырмалы сараптамалық болжам. Fibonacci: 1, 2, 3, 5, 8, 13, 21. CoD = BV + TC + RR; WSJF = CoD / Job Size. Тең ұпайда TC, одан кейін RR жоғары бастама алға шығады.\n",
          "| "+" | ".join(heads)+" |","|"+"---|"*len(heads)]
    md += ["| "+" | ".join(map(str,r))+" |" for r in rows]
    md += ["", "Кілт пен API қауіпсіздігі тәуекелдің шұғылдығы мен шектеулі жұмыс көлеміне байланысты алда. API өнімділігі үшін өлшенген шек бұзылған. Каталог сапасы, толық мобильді жол және ЖИ пилоты көбірек тексеріс пен үйлестіруді қажет етеді. Мобильді бастама жабылған №21 тіркелу ақауын қайта ашпайды. Каталог бастамасы жабылған №19 тест дерегі жұмысынан бөлек.",
           "", "Жоғары қауіпсіздік қатері расталса, қауіпсіздік иесі шұғыл әрекетті WSJF кезегінен тыс бастайды. Ұсынылатын портфельдік WIP — екі белсенді бастама: бір қауіпсіздік және бір өнімділік. Бұл 12 сағаттық жоспар буфері аз кезде назарды бөлуге мүмкіндік береді. Kanban бағандарының шектері өзгермейді."]
    (D/"wsjf-portfolio.md").write_text("\n".join(md)+"\n",encoding="utf-8")
    dora=json.loads((D.parent/"lab10/dora-metrics-results.json").read_text(encoding="utf-8"))
    status_rows=[(s,count[s],lim if lim is not None else "N/A",
                  ("Шектен аспады" if count[s]<=lim else "Асты") if lim is not None else "N/A")
                 for s,lim in (("Backlog",None),("Ready",10),("In Progress",3),("In Review",2),("Blocked",2),("Done",None))]
    risks="".join(f'<li><a href="{ISSUES}{n}">#{n}</a> {escape(issues[n]["title"])} — {escape(issues[n]["state"])}</li>' for n in (18,17,16))
    body=f"""<header><p>TechStore · {stamp}</p><h1>Портфель дашборды</h1><nav><a href="#manager">Жоба менеджері</a><a href="#sponsor">Спонсор</a><a href="#tech">Техникалық жауапты</a></nav></header>
<section id="manager"><h2>Жоба менеджері</h2><p>{len(issues)} Issue · {state['open']} ашық · {state['closed']} жабық. <a href="{ISSUES}">GitHub Issues</a> · <a href="{PROJECT}">Projects</a> · ағымдағы қима. Тарихи күй N/A.</p>
{table(('Баған','Нақты саны','Lab09 жоспарлық шек','Қима бойынша'),status_rows)}
<p>WIP (In Progress + In Review): {count['In Progress']+count['In Review']}. Тақтада шекті мәжбүрлеп қолдану N/A. <a href="../lab09/README.md">Lab09</a>: CFD симуляциялық, нақты тарихи Flow ретінде есептелмеді.</p>
<h3>WSJF · 10 бастама</h3>{table(heads[:-1], [r[:-1] for r in rows])}<p><a href="wsjf-portfolio.md">Бағалардың негіздемесі</a> · сараптамалық жоспар.</p></section>
<section id="sponsor"><h2>Спонсор</h2><p>Жоспарланған бюджет — 11 203 250 ₸, соның ішінде 5 563 250 ₸ резерв. Нақты төлемдер және бюджет ауытқуы — N/A. <a href="../lab08/README.md">Lab08 бюджет құжаты</a> · жоспар, 2026-12-02 Git нұсқасы.</p><p><a href="../lab05/capacity.md">Lab05</a> · жоспарлық таза capacity 322 сағ, бөлінгені 310 сағ, буфер 12 сағ. Қазіргі бос қуат — N/A.</p><p><a href="executive-status-report.html">Басшылық есебі</a> · <a href="decision-options.md">Шешім нұсқалары</a></p></section>
<section id="tech"><h2>Техникалық жауапты</h2><h3>Қауіпсіздік</h3><ul>{risks}</ul><p><a href="../lab07/README.md">Lab07 тәуекел тізілімі</a> · ағымдағы Issue күйі жоғарыда.</p>
{table(('Көрсеткіш','Мәні','Мәртебесі және өлшеу күні'),[
('Lab10 DORA',f"{dora['deployments']} орналастыру; Lead Time 47,41 с; CFR {dora['change_failure_rate_pct']:.0f}%; жиілік {dora['deployment_frequency_per_week']}; Recovery {dora['mean_recovery_minutes']}",'2026-12-09, Lab10; бір оқиға'),
('Lab11 тесттері','18/18 API; 3/3 Playwright; сыртқы UAT 11 NOT RUN, Runbook сыртқы тексерісі ашық','2026-12-09, оқшауланған орта'),
('API және каталог','p95 1,89 с / <500 мс; алғашқы карточка 2,837 с / <2 с','2026-12-09, екі шек те бұзылды'),
('Lab12 Macro F1','Baseline 38,70%; zero және guided 0%; Schema 39,90% / 80%','2026-12-09, ADR бойынша енгізілмейді'),
('Lab13 есептер','2 DRAFT; 2/36 ұсыныс қатесі; адам уақыты N/A','2026-12-09, Task Scheduler қолмен сынақтан өтті')])}
<p><a href="../lab10/README.md">DORA</a> · <a href="../lab11/README.md">QA және өнімділік</a> · <a href="../lab12/evaluation-results.md">ЖИ бағасы</a> · <a href="../lab13/README.md">Есеп автоматтандыру</a></p></section>"""
    style="""*{box-sizing:border-box}body{margin:0 auto;max-width:1150px;padding:1.25rem;font:16px system-ui;color:#192b38;background:#edf3f3}header,section{background:#fff;padding:1.4rem;margin-bottom:1rem;border-radius:.5rem}h1{margin:.2rem 0 1rem}h2{color:#244b53}nav{display:flex;gap:1rem;flex-wrap:wrap}a{color:#095b79}table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:.45rem;border-bottom:1px solid #ccd8dc;overflow-wrap:anywhere}th{background:#e7eeee}@media(max-width:700px){section{overflow:auto}table{min-width:580px}}"""
    (D/"dashboard.html").write_text(f'<!doctype html><html lang="kk"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>TechStore портфелі</title><style>{style}</style><body>{body}</body></html>\n',encoding="utf-8")
    lines = (D/"executive-status-report.md").read_text(encoding="utf-8").splitlines()
    executive = []
    for line in lines:
        if line.startswith("# "):
            executive.append(f"<h1>{escape(line[2:])}</h1>")
        elif line.startswith("## "):
            executive.append(f"<h2>{escape(line[3:])}</h2>")
        elif line:
            executive.append(f"<p>{escape(line)}</p>")
    print_style = """@page{size:A4;margin:17mm}body{font:11pt/1.45 system-ui;margin:18px auto;
      max-width:175mm;color:#182c39}h1{font-size:23pt;margin:.2em 0}h2{font-size:14pt;color:#35505b;
      margin:1.1em 0 .2em;break-after:avoid}p{margin:.4em 0}
      @media print {body{margin:0;max-width:none}p{break-inside:avoid}}"""
    (D/"executive-status-report.html").write_text(
        '<!doctype html><html lang="kk"><meta charset="utf-8"><title>TechStore — басшылық есебі</title>'
        f'<style>{print_style}</style><body>{"".join(executive)}</body></html>\n', encoding="utf-8")
    print(stamp, state, count, [(r[0], r[8]) for r in rows])


if __name__=="__main__":
    build()
