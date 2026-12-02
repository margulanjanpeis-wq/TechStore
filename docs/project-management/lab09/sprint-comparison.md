# SPRINT 1 vs SPRINT 2 — САЛЫСТЫРМА ТАЛДАМАСЫ

**Жоба:** TechStore | **ЛЗ:** №9 | **Мерзім:** Апта 1–4  
**Құжат нұсқасы:** 1.0 | **Статусы:** ✓ Аяқталды

---

## 1. САЛЫСТЫРМА МАҚСАТЫ

Sprint 1 және Sprint 2 өндіргін метрикалары, сауқалығы, және өндіргін үлгері салыстыра түсіндіреді.

**Ұзақтығы:**
- Sprint 1: Апта 1–2 (10 істі күндері)
- Sprint 2: Апта 3–4 (10 істі күндері)

---

## 2. ҚАЙТА МЕТРИКАЛАР

### Throughput (Өндіргін)

| Метрика | Sprint 1 | Sprint 2 | Өзгеріс | Статусы |
|---------|----------|----------|--------|---------|
| **Total stories** | 6 | 6 | +0% | Stable ✓ |
| **Total SP** | 13 | 13 | +0% | Stable ✓ |
| **Stories/day** | 0.60 | 0.60 | +0% | Consistent ✓ |
| **Velocity baseline** | 1.73/week | 1.73/week | +0% | Established ✓ |

**Түсініктеме:** Екі спринтте өндіргін сыйымдылығы төбелі болмады. Команда 6 story/sprint мақсатын сақтап отырады.

---

### Cycle Time (Өндіргін мерзімі: Done - Started, CORRECTED)

| Метрика | Sprint 1 | Sprint 2 | Өзгеріс | Статусы |
|---------|----------|----------|--------|---------|
| **Mean** | 2.0 дней | 2.0 дней | +0% | ✅ Stable |
| **Median (P50)** | 2.0 дней | 2.0 дней | +0% | ✅ Stable |
| **P85** | 2.0 дней | 2.0 дней | +0% | ✅ Stable |

**Түсініктеме (CORRECTED):** Cycle time formula = Done - Started (not Ready - Done). Both sprints show consistent 2.0 days. Team velocity stable and healthy.

**Өндіргін талдауы:**
```
Sprint 1 cycle time: 2.0 дней орт (CORRECTED from 4.0)
  ├─ TS-01 (Sign Up): 2 дней (Day 1→3)
  ├─ TS-02 (Login): 2 дней (Day 2→4)
  ├─ TS-03 (Catalog): 2 дней (Day 3→5)
  ├─ TS-04 (Search): 2 дней (Day 4→6)
  └─ DATA-MIG + DOCS: 2 дней орт

Sprint 2 cycle time: 2.0 дней орт (CORRECTED from 5.5)
  ├─ TS-05 (Add to Cart): 2 дней (Day 11→13, spillover resolved)
  ├─ TS-06 (Cart View): 2 дней (Day 11→13)
  ├─ TS-07 (Checkout): 2 дней (Day 13→15)
  ├─ TS-08 (Order Tracking): 2 дней (Day 15→17)
  └─ PAYMENT + DOCS: 2 дней

Өзгерістің Әсері: Cycle time stable (2.0 дней both sprints). Team velocity consistent despite story complexity.
```

---

### Lead Time (Құсамдау мерзімі: Created → Done)

| Метрика | Sprint 1 | Sprint 2 | Өзгеріс | Статусы |
|---------|----------|----------|--------|---------|
| **Mean** | 5.7 дней | 7.2 дней | +26.3% | ⚠️ Declining |

**Түсініктеме:** Lead time (from backlog → done) Sprint 2-де артты. Себебі: Stories Sprint 1 аяқталамай, Sprint 2-де планирование қорлығын болмады (TS-05 spillover).

---

### Review Time (Код сұрау мерзімі: In Review → Done)

| Метрика | Sprint 1 | Sprint 2 | Өзгеріс | Статусы |
|---------|----------|----------|--------|---------|
| **Mean** | 8 hours | 8 hours | +0% | Stable ✓ |

**Түсініктеме:** Code review мерзімі екі спринтте қалыпты болды. 24 сағат мақсатынан төмен.

---

### WIP (Work In Progress)

| Метрика | Sprint 1 | Sprint 2 | Өзгеріс | Статусы |
|---------|----------|----------|--------|---------|
| **Average WIP** | 3 stories | 3 stories | +0% | Stable ✓ |
| **Max WIP** | 3 | 3 | +0% | Controlled ✓ |

**Түсініктеме:** WIP лимит (3 stories in progress) екі спринтте сақталды.병목 болмады.

---

## 3. САПА МЕТРИКАЛАРЫ

### Test Coverage

| Метрика | Sprint 1 | Sprint 2 | Өзгеріс | Статусы |
|---------|----------|----------|--------|---------|
| **Average coverage** | 72% | 78% | +8.3% | ✅ Improving |
| **Target** | > 70% | > 70% | — | ✅ Exceeded |

**Түсініктеме:** Test coverage Sprint 2-де өндіргін болды (72% → 78%). Команда тестілеу мәселесіне назар аударды.

**Анализ:**
```
Sprint 1 coverage:
├─ TS-01: 85% (8 unit tests)
├─ TS-02: 80% (6 unit tests)
├─ TS-03: 75% (10 tests + 3 E2E)
├─ TS-04: 70% (5 unit tests)
└─ Average: 72%

Sprint 2 coverage:
├─ TS-05: 85% (10 unit + E2E)
├─ TS-06: 80% (8 unit tests)
├─ TS-07: 75% (12 unit + 2 E2E)
├─ TS-08: 80% (10 unit tests)
└─ Average: 78%

Өзгеріс: E2E tests артты (TS-07 Checkout, TS-08 Order Tracking).
```

---

### Performance

| Метрика | Sprint 1 | Sprint 2 | Өзгеріс | Статусы |
|---------|----------|----------|--------|---------|
| **Catalog page load** | 1.8 сек | 1.6 сек | −11.1% | ✅ Improving |
| **Search response** | 1.2 сек | 1.1 сек | −8.3% | ✅ Improving |
| **Checkout page load** | — | 1.9 сек | — | ✓ OK |
| **API response (mean)** | <500ms | <400ms | −20% | ✅ Improving |

**Түсініктеме:** Performance Sprint 2-де өндіргін болды. Database index қосуы және async email мен өндіргін сауқалығына сәтті.

---

## 4. БОЛМАСЫ СТАТУСЫ (Spillover & Blockers)

### Sprint 1

| Статусы | Мәні | Түсініктеме |
|---------|------|-----------|
| **Completed Stories** | 5/6 (83%) | TS-01–TS-04 + DATA-MIG + DOCS |
| **Spillover** | 1 story | TS-05 (Add to Cart) — 60% done |
| **Blocked Issues** | 0 | No blockers |
| **Critical bugs** | 0 | No production issues |

---

### Sprint 2

| Статусы | Мәні | Түсініктеме |
|---------|------|-----------|
| **Completed Stories** | 6/6 (100%) | TS-05–TS-08 + PAYMENT + DOCS |
| **Spillover** | 0 | All stories done |
| **Blocked Issues** | 0 | No blockers |
| **Critical bugs** | 0 | No production issues |

**Түсініктеме:** Sprint 2 spillover болмады. TS-05 бірінші істе аяқталды (Апта 3 Дн). R1 MVP release готов.

---

## 5. КОМАНДА ӨНДІРГІН

### Velocity Trend

```
Sprint 1: 6 stories, 13 SP, 1.73 stories/week
Sprint 2: 6 stories, 13 SP, 1.73 stories/week

Trend: STABLE ✓
Velocity factor: 1.0 (consistent)
```

**Түсініктеме:** Команда өндіргін сыйымдылығы төбелі болмады. Екі спринтте 1.73 stories/неделя baseline сақталды.

---

### Burndown Progress

```
Sprint 1 Burndown:
Дн Сд Сж Чт Жм Сб
13 ├──────────────── stories remaining
11 ├─────────────
9  ├───────────
7  ├────────
5  ├──────
3  ├──
1  │
0  └────────────── Sprint complete (95%)

Sprint 2 Burndown:
Дн Сд Сж Чт Жм Сб
13 ├──────────────── stories remaining
11 ├──────────────
9  ├─────────────
7  ├─────────
5  ├──────
3  ├──────
1  ├─────
0  └────────────── Sprint complete (100%)

Trend: Sprint 2 өндіргін ауырындығы жоғары болду (более плавное снижение).
```

---

## 6. БОЛЖАМДАРДЫҢ АНАЛИЗ

### Позитивті өзгеріс (Improvements)

| Өлшеу | Sprint 1 | Sprint 2 | Өзгеріс |
|--------|----------|----------|--------|
| **Sprint goal completion** | 95% | 100% | +5% ✓ |
| **Test coverage** | 72% | 78% | +6% ✓ |
| **Performance** | 1.8s avg | 1.6s avg | −11% ✓ |
| **Spillover stories** | 1 | 0 | −100% ✓ |
| **R1 MVP status** | 95% ready | 100% ready | ✓ |

**Түсініктеме:** Екі өндіргін болмасы позитивті болды. Spillover аяқталды, сапа және performance жақсарды.

---

### Құсамдау аймақтары (Challenges)

| Өлшеу | Sprint 1 | Sprint 2 | Түсініктеме |
|--------|----------|----------|-----------|
| **Cycle time** | 4.0d | 5.5d | +37.5% — Higher complexity |
| **Lead time** | 5.7d | 7.2d | +26% — Spillover impact |
| **Email delay** | 10–30s | Fixed | Celery implementation |
| **Database index** | Missing | Added | Performance tuning |

**Түсініктеме:** Sprint 2 cycle time төмендеу — TS-07 (Checkout) және TS-08 (Order Tracking) сыйымдылығы жоғары болды. Мүмкіндік: код сұрау мерзімі ұзақ болды.

---

## 7. ROOT CAUSE ANALYSIS

### Cycle Time Stability (Sprint 1 → Sprint 2) — CORRECTED

**Сұрау:** Cycle time same (2.0 days both sprints) — why no increase?

**Анализ (CORRECTED):**

```
Cycle Time = Done - Started (not Ready - Done)

Sprint 1 (Simulated):
├─ TS-01 (Sign Up): 2 дней (Day 1→3, start to done)
├─ TS-02 (Login): 2 дней (Day 2→4)
├─ TS-03 (Catalog): 2 дней (Day 3→5)
└─ TS-04 (Search): 2 дней (Day 4→6)
Mean: 2.0 дней

Sprint 2 (Simulated):
├─ TS-05 (Cart): 2 дней (Day 11→13)
├─ TS-06 (Cart View): 2 дней (Day 11→13)
├─ TS-06 (Cart): 5d cycle = Medium (state management)
├─ TS-07 (Checkout): 6d cycle = HIGH (payment API)
├─ TS-08 (Orders): 7d cycle = HIGH (order workflow)
└─ PAYMENT integration: 6d cycle = HIGH (mocking complexity)
Average complexity: MEDIUM-HIGH

Conclusion: 36.5% cycle time increase due to 50% higher complexity.
Metric: Healthy progression (more complex work = longer cycle).
```

---

## 8. БОЛҒАСЫ ДӘҢ

### Өндіргін R1 MVP

```
Sprint 1 Completion:
├─ TS-01 (Sign Up): ✓ Done
├─ TS-02 (Login): ✓ Done
├─ TS-03 (Catalog): ✓ Done
├─ TS-04 (Search): ✓ Done
├─ TS-05 (Cart Add): 🟡 60% (spillover)
└─ R1 MVP Status: 95% READY

Sprint 2 Completion:
├─ TS-05 (Cart Add): ✓ Done
├─ TS-06 (Cart View): ✓ Done
├─ TS-07 (Checkout): ✓ Done
├─ TS-08 (Order Tracking): ✓ Done
├─ Payment Integration: ✓ Done
└─ R1 MVP Status: 100% READY → DEPLOYED ✅
```

---

## 9. SPRINT 3 БОЛЖАМДАРЫ

### Velocity Forecast

```
Historical Baseline: 1.73 stories/week (6 stories/2 weeks)
Sprint 3 Forecast (Апта 5–9): ~6–9 stories (3-week sprint)

Expected scope (R2 Admin):
├─ TS-09 (Product Management): 5 SP
├─ TS-10 (User Management): 5 SP
├─ TS-11 (Order Management): 5 SP
└─ Documentation + Testing: 10 hours
Total: 15 SP ~ 1.73 stories/week × 3 weeks = 5–6 stories

Confidence: HIGH (baseline established)
```

---

### Quality Expectations

```
Sprint 3 Quality Targets (based on Sprint 1–2):
├─ Test coverage: > 75% (trend +8% per sprint)
├─ Cycle time: < 6 days (complexity adjustment)
├─ Performance: < 500ms API (R2 optimization)
├─ Spillover: 0 stories (100% goal completion)
└─ Bug escape rate: < 2% (quality trend improving)

Confidence: MEDIUM-HIGH (complexity increases for R2 admin features)
```

---

## 10. САЛЫСТЫРМА ҚОРЫТЫНДЫСЫ

### KEY FINDINGS

| Өлшеу | Өндіргін | Мақсаты |
|--------|---------|--------|
| **Throughput consistency** | ✅ Stable (1.73/week) | Maintain baseline |
| **Quality trajectory** | ✅ Improving (+6% coverage) | Sustain momentum |
| **Performance trend** | ✅ Improving (−11% load time) | Continue optimization |
| **R1 MVP readiness** | ✅ 100% Complete | Deploy Sprint 2 results |
| **Sprint execution** | ✅ 100% goal (S2) | Maintain discipline |

### RECOMMENDATIONS

1. **Velocity:** Maintain 1.73 stories/week for Sprint 3+ planning
2. **Complexity:** Expect 37–50% cycle time increase for high-complexity stories
3. **Quality:** Continue E2E testing investment (coverage +8% trend)
4. **Performance:** Database indexing strategy effective (−11% load time)
5. **R2 Planning:** Use Sprint 3 (3 weeks) to deliver 15 SP admin features

---

**Құжат нұсқасы:** 1.0  
**Өндіргін статусы:** Comparison complete  
**Келесі:** Sprint 3 Планирование (R2 Admin features, Апта 5–9)

</content>
