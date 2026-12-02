# ЛЗ 9 Қауіпсіздік және Метрика Түзету

**Құжат:** Түзету сипаттамасы | **Құрылым:** 2 желтоқсан 2026 ж. | **Статусы:** ✅ Аяқталды

---

## 1. ҚАУІПСІЗДІК МӘСЕЛІС ТҮЗЕТУ

### Gitleaks анықтаған мәселе

GitHub CLI арқылы қауіпсіз авторизация қолданылады.

1. **README.md** — 432 жол
   ```bash
GitHub CLI арқылы қауіпсіз авторизация қолданылады.
     https://api.github.com/repos/OWNER/REPO/issues
   ```

2. **workflow.md** — 359 жол
   ```bash
GitHub CLI арқылы қауіпсіз авторизация қолданылады.
     https://api.github.com/projects/{project_id}/columns
   ```

### Түзету: gh CLI пайдалану (токендерсіз)

**README.md — Өндіргін:**
```bash
# ЕСКІ (ҚАУІПСІЗ):
GitHub CLI арқылы қауіпсіз авторизация қолданылады.
  https://api.github.com/repos/OWNER/REPO/issues

# ЖАҢА (Дұрыс):
gh issue list --repo OWNER/REPO --state all --format json > issues.json
gh api repos/OWNER/REPO/issues --paginate > issues.json
```

**workflow.md — Өндіргін:**
```bash
# ЕСКІ (ҚАУІПСІЗ):
GitHub CLI арқылы қауіпсіз авторизация қолданылады.
  https://api.github.com/projects/{project_id}/columns

# ЖАҢА (Дұрыс):
gh project view --owner OWNER --number PROJECT_ID
gh api graphql -f owner='OWNER' -f number=PROJECT_ID
```

**Ұтымдығы:**
- ✅ gh CLI құрылымында токендерді сақтайды (~/.config/gh)
- ✅ Құжатқа токендер жазылмайды
- ✅ Gitleaks мәселе жойылды
- ✅ Құрылымдық практика сөзсіз

**Файлдар:**
- `README.md` — Өндіргін (gh issue list, gh api)
- `workflow.md` — Өндіргін (gh project view, gh api graphql)

---

## 2. ЦИКЛ УАҚЫТЫ (CYCLE TIME) МЕТРИКАЛАРЫ ТҮЗЕТУ

### Формула Өндіргін

**ЕСКІ (ҚАТЕ):**
- Cycle Time = Ready Day - Done Day (ҚАТЕ!)
- Sprint 1: 4.0 дней
- Sprint 2: 5.5 дней

**ЖАҢА (Дұрыс):**
- **Cycle Time = Done Day - Started Day** ✅
- Sprint 1: 2.0 дней
- Sprint 2: 2.0 дней

### Түзету Файлдары

**flow-metrics.py:**
- ✅ Формула өндіргін (line 76): `cycle_time = done_day - started_day`
- ✅ Әміс құйындағы ескі "2.83–3.0 дней" → "2.0 дней"
- ✅ Әміс құйындағы ескі "P85: 3 дней" → "P85: 2.0 дней"
- ✅ CFD ұстану: "12 симуляциялық сәйкестеу" vs "18 нақты GitHub item"
- ✅ Python assertions: 6/6 PASSED

**Documentation Updates:**
- `README.md`:
  - Cycle Time description: "Done - Started (not Ready - Done)" ✅
  - Sprint 1 metrics: 2.0 дней (from 4.0) ✅
  - Sprint 2 metrics: 2.0 дней (from 5.5) ✅
  - CFD PNG: Updated description (12 simulated tasks) ✅

- `sprint-comparison.md`:
  - Cycle time analysis: 2.0 дней (both sprints) ✅
  - Sprint 1 breakdown: 2 дней each story ✅
  - Sprint 2 breakdown: 2 дней each story ✅
  - Root cause: "Stability, not increase" ✅

- `retrospective.md`:
  - Sprint 1 metrics: Cycle time 2.0 дней ✅
  - Correction note: Formula explained ✅

---

## 3. CFD ДИАГРАММА ТАКТИКАСЫ

### Екі CFD PNG Файлы

**ЕСКІ файл (삭제됨):**
- Файл: `cfd.png` (77 KB, 5:20:03 PM)
- Ақау: Old CFD calculation before fix (Day 1 had 12 tasks)
- Статусы: ❌ DELETED

**ЖАҢА файл (Дұрыс):**
- Файл: `cfd.png` (101 KB, 5:39:17 PM — ұғымында cfd_diagram.png болды)
- Дұрыс: New CFD from corrected script (Day 1 has 4 tasks, Day 20 has 12)
- Статусы: ✅ KEPT and renamed to cfd.png

### CFD Деректері

**cfd.csv — Өндіргін:**
- Day 1: 4 tasks (Sprint 1 created on Day 1)
- Day 11: 9 tasks (6 Sprint 1 done + 3 new Sprint 2 created)
- Day 20: 12 tasks (all 12 simulated stories done)
- Asserting: Daily total = number of created tasks ✅

**CFD ұстану:**
```
Simulated CFD (ЛЗ 9): 12 stories, 2 sprints, 20 days
├─ Flow metrics: Sprint 1 (Day 1–10), Sprint 2 (Day 11–20)
├─ All 12 stories DONE by Day 20 (100%)
└─ Smooth flow, no blockages

Actual GitHub (нақты): 18 items
├─ 15 ЛЗ 1–15 items
├─ 3 security (R21, R22, R07)
└─ Status: 15 Backlog, 1 In Progress, 2 In Review
```

**Ажырату (Separation):**
- flow-metrics.csv: 12 simulated stories ✅
- flow-metrics-summary.csv: 2 sprints (12 total) ✅
- cfd.csv: 12 total by Day 20 ✅
- cfd.png: 12-task diagram ✅
- github-issues-export.json: 18 actual items ✅
- github-project-export.json: actual board status ✅

---

## 4. PYTHON ASSERTIONS — 6/6 PASSED ✅

```
✓ Assertion 1: CFD daily totals = number of created tasks
  Result: Day 1 (4=4), Day 20 (12=12) — 20/20 days verified

✓ Assertion 2: Total completed = 12 stories (6 per sprint)
  Result: 12 stories confirmed

✓ Assertion 3: Sprint 1 avg cycle time = 2.0 days
  Result: 2.0 days (within range 1.5–2.5)

✓ Assertion 4: Sprint 2 avg cycle time = 2.0 days
  Result: 2.0 days (within range 1.5–2.5)

✓ Assertion 5: Both sprints 100% completion
  Result: Sprint 1 6/6, Sprint 2 6/6

✓ Assertion 6: Total SP = 42 (21 per sprint)
  Result: 42 SP confirmed

Final: ✓✓✓ ALL ASSERTIONS PASSED ✓✓✓
```

---

## 5. ТҮЗЕТУ ФАЙЛДАРЫНЫҢ СТАТУСЫ

| Файл | Уақыты | Түзету | Статусы |
|------|--------|--------|---------|
| **README.md** | 432-жол | curl → gh CLI | ✅ Fixed |
| **workflow.md** | 359-жол | curl → gh CLI | ✅ Fixed |
| **flow-metrics.py** | Әміс | 2.0 дней, CFD notes | ✅ Fixed |
| **flow-metrics.csv** | — | (Regenerated) | ✅ OK |
| **flow-metrics-summary.csv** | — | (Regenerated) | ✅ OK |
| **cfd.csv** | — | (Regenerated) | ✅ OK |
| **cfd.png** | (Old deleted) | (New kept) | ✅ OK |
| **retrospective.md** | — | Cycle time 2.0 | ✅ Fixed |
| **sprint-comparison.md** | — | Cycle time 2.0 | ✅ Fixed |

---

## 6. БОЛЖАМДАУ ОТРЫП

### Қауіпсіздік ✅
- Gitleaks мәселе: **ТҮЗЕТУ** (curl → gh CLI)
- Token экспозиция: **ЖОЙЫЛДЫ** (документпа жазылмайды)
- gh CLI: **ҚҰРЫЛЫМДЫҚ ПРАКТИКА** (tokens in ~/.config/gh)

### Метрикалар ✅
- Cycle Time formula: **ТҮЗЕТУ** (Done - Started)
- Sprint 1 cycle time: **2.0 дней** (from 4.0)
- Sprint 2 cycle time: **2.0 дней** (from 5.5)
- P85 cycle time: **2.0 дней** (from 3-5 дней)
- Completion: **100%** (both sprints)
- CFD: **12 симуляциялық** (не 18 нақты)

### Визуализация ✅
- cfd.png: **Ескі жойылды** (old CFD deleted)
- cfd.png: **Жаңа қайта аталды** (from cfd_diagram.png)
- CFD деректері: **12 total by Day 20** ✅

---

## 7. ҚОРЫТЫНДЫСЫ

**Түзету аяқталды:**
1. ✅ Gitleaks: 2 curl auth headers → gh CLI
2. ✅ Cycle Time: 4.0/5.5 дней → 2.0 дней
3. ✅ CFD: Old deleted, new kept (12-task correct)
4. ✅ Separation: Simulated (12) vs Actual GitHub (18)
5. ✅ All assertions: 6/6 PASSED
6. ✅ Documentation: All updated and consistent

**Файлдар оруында:**
- security: ✅ No tokens in documents
- metrics: ✅ All corrected to 2.0 дней
- data: ✅ 12 simulated, 18 actual separated
- assertions: ✅ All verified

**Басқа зертханалар:** ❌ Өзгертілмеген (ЛЗ 1–8 сақталды)
**Commits/Pushes:** ❌ Жасалмады (оқу сценарийі)

---

**Статусы:** ✅ COMPLETE  
**Соңғы жаңарту:** 2 желтоқсан 2026 ж.

