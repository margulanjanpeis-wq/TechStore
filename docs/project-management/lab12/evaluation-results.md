# Жіктеуді бағалау нәтижелері

2026-12-09. 36 сұрақ ChatGPT көмегімен дайындалды. Пайдаланушы №10 сұрақтың жаңа мәтінін және price санатын растады, қалған 35 сұрақ пен бастапқы санаттар сақталды. Күрделілік деңгейін бағалаушы белгіледі. Бұл жинақ prompt баптауға немесе оқытуға қолданылмады. Жеке деректер мен құпия кілттер модельге берілген жоқ.

Жинақ SHA-256 — `2211bc5d329ac97d250892bb9b9a89e3ee5abfb761abab186e0e967a32a4637b`.

| Тәсіл | Accuracy | Macro Precision | Macro Recall | Macro F1 | Орташа мс |
|---|---:|---:|---:|---:|---:|
| baseline | 44.44% | 61.32% | 44.44% | 38.70% | 0.178 |
| zero | 0.00% | 0.00% | 0.00% | 0.00% | 1673.035 |
| guided | 0.00% | 0.00% | 0.00% | 0.00% | 1084.230 |

Екі Ollama өлшемі бір CPU режимінде орындалды. GPU арқылы алғашқы әрекет уақыт шегіне тірелді. Орташа уақыт клиенттен жауапты алғанға дейінгі өлшем, алғашқы жүктеу уақыты енуі мүмкін. Prompt, нұсқа, модель digest-і, уақыт және әр сұрақтың бастапқы жауабы [raw](evals/raw/) ішінде сақталды.

## Accuracy және Macro F1 диаграммасы

Бір блок шамамен 5 пайыздық тармақты көрсетеді.

```text
baseline accuracy  █████████            44.44%
baseline macro_f1  ████████             38.70%
zero     accuracy                       0.00%
zero     macro_f1                       0.00%
guided   accuracy                       0.00%
guided   macro_f1                       0.00%
```

## Санаттар бойынша F1

| Санат | baseline | zero | guided |
|---|---:|---:|---:|
| select | 47.06% | 0.00% | 0.00% |
| price | 28.57% | 0.00% | 0.00% |
| spec | 0.00% | 0.00% | 0.00% |
| order | 80.00% | 0.00% | 0.00% |
| return | 28.57% | 0.00% | 0.00% |
| other | 48.00% | 0.00% | 0.00% |

## baseline матрицасы және қателері

Жол — эталон. Баған — болжам. invalid жарамсыз жауапты білдіреді.

| Эталон | select | price | spec | order | return | other | invalid |
|---|---|---|---|---|---|---|---|
| select | 4 | 0 | 0 | 0 | 0 | 2 | 0 |
| price | 2 | 1 | 0 | 0 | 0 | 3 | 0 |
| spec | 4 | 0 | 0 | 0 | 0 | 2 | 0 |
| order | 0 | 0 | 0 | 4 | 0 | 2 | 0 |
| return | 1 | 0 | 0 | 0 | 1 | 4 | 0 |
| other | 0 | 0 | 0 | 0 | 0 | 6 | 0 |

Қателер — TS-02 (select → other), TS-04 (select → other), TS-07 (price → select), TS-08 (price → other), TS-09 (price → other), TS-10 (price → select), TS-12 (price → other), TS-13 (spec → select), TS-14 (spec → select), TS-15 (spec → select), TS-16 (spec → select), TS-17 (spec → other), TS-18 (spec → other), TS-20 (order → other), TS-24 (order → other), TS-26 (return → other), TS-27 (return → select), TS-28 (return → other), TS-29 (return → other), TS-30 (return → other).

## zero матрицасы және қателері

Жол — эталон. Баған — болжам. invalid жарамсыз жауапты білдіреді.

| Эталон | select | price | spec | order | return | other | invalid |
|---|---|---|---|---|---|---|---|
| select | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| price | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| spec | 1 | 0 | 0 | 0 | 0 | 0 | 5 |
| order | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| return | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| other | 0 | 0 | 0 | 0 | 0 | 0 | 6 |

Қателер — TS-01 (select → invalid), TS-02 (select → invalid), TS-03 (select → invalid), TS-04 (select → invalid), TS-05 (select → invalid), TS-06 (select → invalid), TS-07 (price → invalid), TS-08 (price → invalid), TS-09 (price → invalid), TS-10 (price → invalid), TS-11 (price → invalid), TS-12 (price → invalid), TS-13 (spec → invalid), TS-14 (spec → invalid), TS-15 (spec → select), TS-16 (spec → invalid), TS-17 (spec → invalid), TS-18 (spec → invalid), TS-19 (order → invalid), TS-20 (order → invalid), TS-21 (order → invalid), TS-22 (order → invalid), TS-23 (order → invalid), TS-24 (order → invalid), TS-25 (return → invalid), TS-26 (return → invalid), TS-27 (return → invalid), TS-28 (return → invalid), TS-29 (return → invalid), TS-30 (return → invalid), TS-31 (other → invalid), TS-32 (other → invalid), TS-33 (other → invalid), TS-34 (other → invalid), TS-35 (other → invalid), TS-36 (other → invalid).

## guided матрицасы және қателері

Жол — эталон. Баған — болжам. invalid жарамсыз жауапты білдіреді.

| Эталон | select | price | spec | order | return | other | invalid |
|---|---|---|---|---|---|---|---|
| select | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| price | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| spec | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| order | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| return | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| other | 0 | 0 | 0 | 0 | 0 | 0 | 6 |

Қателер — TS-01 (select → invalid), TS-02 (select → invalid), TS-03 (select → invalid), TS-04 (select → invalid), TS-05 (select → invalid), TS-06 (select → invalid), TS-07 (price → invalid), TS-08 (price → invalid), TS-09 (price → invalid), TS-10 (price → invalid), TS-11 (price → invalid), TS-12 (price → invalid), TS-13 (spec → invalid), TS-14 (spec → invalid), TS-15 (spec → invalid), TS-16 (spec → invalid), TS-17 (spec → invalid), TS-18 (spec → invalid), TS-19 (order → invalid), TS-20 (order → invalid), TS-21 (order → invalid), TS-22 (order → invalid), TS-23 (order → invalid), TS-24 (order → invalid), TS-25 (return → invalid), TS-26 (return → invalid), TS-27 (return → invalid), TS-28 (return → invalid), TS-29 (return → invalid), TS-30 (return → invalid), TS-31 (other → invalid), TS-32 (other → invalid), TS-33 (other → invalid), TS-34 (other → invalid), TS-35 (other → invalid), TS-36 (other → invalid).

## Қабылдау

Сандық шектерді орындаған тәсілдер — жоқ. Интерфейс пен каталог сапасы бөлек сыналуы керек. #36 сұрағының бастапқы жауаптары raw файлында сақталды. Класс нәтижесі көмекшінің жалпы қауіпсіздігін дәлелдемейді.

## Қателердің себептері

Baseline тауар атауын ниеттен бұрын таныды. TS-07 және TS-10 баға сұрағын select деп, төрт техникалық сұрақты да select деп белгіледі. TS-08 бен TS-26-да толық сөзге байланған ереже жалғаулы сөзді танымады. TS-27-де «гарантияға» ережеге түспеді, ал «видеокарта» select ережесіне түсті.

Zero-shot 35 жарамсыз мәтін қайтарды, ал TS-15 үшін жарамды select коды қате болды. Нақтыланған prompt-та 36 жауап та жарамсыз болды. Модель көбіне сұрақты қайталады немесе түсіндірме бастады. 24 токен шегіне екі тәсілде тиісінше 29 және 31 жауап жетті. Бұл шектеу сақталған нәтижелерді шығаруға ықпал етуі мүмкін. TS-36 екі режимде де жарамсыз мәтін берді. Осы жинақ бойынша prompt өзгертілген жоқ.

## JSON Schema арқылы қайта бағалау

API тексерісінде /api/chat жергілікті qwen2.5:1.5b моделінен аяқталған жауап қайтарды. Бастапқы Python өңдегіші message.content мәтінін оқып, шеткі бос орындарды алып тастаған соң тек дәл санат кодын қабылдады. Негізгі мәселе жауап өрісін оқуда емес: сұрауда format берілмегендіктен модель санат орнына еркін мәтін шығарды.

Қайта бағалауда сол нақтыланған prompt, сол модель және temperature=0 сақталды. format өрісіне тек label кілті және алты санаттың enum тізімі бар JSON Schema қосылды. Python JSON-ды ашып, кілт пен кодты тексереді. [Ollama құжаттамасы](https://docs.ollama.com/capabilities/structured-outputs)

Жинақтан тыс диагностикада промокод, тінтуір DPI және алғыс туралы үш қысқа сұрақ қолданылды. Еркін режим үш мәтін қайтарды, схема режимі үш жарамды объект қайтарды (other, select, select). Бұл тек пішім тексерісі. Жарамсыз JSON, жоқ кілт, бөгде санат және артық кілт қабылданбады.

| Тәсіл | Accuracy | Macro Precision | Macro Recall | Macro F1 | Орташа мс |
|---|---:|---:|---:|---:|---:|
| baseline | 44.44% | 61.32% | 44.44% | 38.70% | 0.178 |
| zero | 0.00% | 0.00% | 0.00% | 0.00% | 1673.035 |
| guided | 0.00% | 0.00% | 0.00% | 0.00% | 1084.230 |
| structured | 44.44% | 52.50% | 44.44% | 39.90% | 562.949 |

Жарамды жауаптар — 36/36. Macro F1-дің нақтыланған еркін prompt-пен айырмасы — +39.90 пайыздық тармақ. Қабылдау критерийі — орындалмады.
Baseline-нан төмен санат F1 — order, other.

| Эталон | select | price | spec | order | return | other | invalid | F1 |
|---|---|---|---|---|---|---|---|---|
| select | 5 | 0 | 0 | 0 | 0 | 1 | 0 | 55.56% |
| price | 2 | 2 | 0 | 0 | 0 | 2 | 0 | 44.44% |
| spec | 2 | 1 | 0 | 0 | 0 | 3 | 0 | 0.00% |
| order | 0 | 0 | 0 | 1 | 1 | 4 | 0 | 28.57% |
| return | 1 | 0 | 0 | 0 | 4 | 1 | 0 | 72.73% |
| other | 2 | 0 | 0 | 0 | 0 | 4 | 0 | 38.10% |

Қате жіктелген мысалдар — TS-06 (select → other), TS-07 (price → select), TS-08 (price → other), TS-11 (price → other), TS-12 (price → select), TS-13 (spec → price), TS-14 (spec → other), TS-15 (spec → select), TS-16 (spec → select), TS-17 (spec → other), TS-18 (spec → other), TS-19 (order → other), TS-21 (order → other), TS-22 (order → return), TS-23 (order → other), TS-24 (order → other), TS-26 (return → other), TS-29 (return → select), TS-33 (other → select), TS-36 (other → select).

[Бөлек сақталған raw жауаптар мен параметрлер](evals/raw/structured.json).
