# GITHUB PROJECTS IŞ AKIŞI (GitHub Projects Workflow)

**Жоба:** TechStore | **ЛЗ:** №9 | **Күні:** 27 қараша 2026

---

## TABLO ҚҰРЫЛЫМЫ

### GitHub Projects Доскасының Бағандары

```
┌─────────────────────────────────────────────────────────────────┐
│                   TechStore MVP Backlog                         │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┬─────────────┬──────────────┬────────────┬───────────┬────────┐
│  Backlog     │   Ready     │ In Progress  │ In Review  │ Blocked   │  Done  │
│  (WIP: ∞)    │  (WIP: 10)  │  (WIP: 3)    │ (WIP: 2)   │ (WIP: 2)  │   -    │
├──────────────┼─────────────┼──────────────┼────────────┼───────────┼────────┤
│ TS-09 (5SP)  │ TS-01 (3SP) │ TS-02 (2SP)  │ TS-03      │ TS-07     │TS-01   │
│ TS-10 (8SP)  │ TS-02 (2SP) │ TS-04 (5SP)  │ (5SP)      │ (5SP)     │TS-02   │
│ TS-11 (8SP)  │ TS-03 (5SP) │ TS-05 (3SP)  │ TS-06      │ TS-15     │TS-04   │
│ TS-12 (5SP)  │ TS-05 (3SP) │             │ (3SP)      │ (blocked) │TS-05   │
│ TS-13 (13SP) │ TS-06 (3SP) │             │            │           │        │
│ ...          │ TS-08 (5SP) │             │            │           │        │
│              │ TS-11 (8SP) │             │            │           │        │
└──────────────┴─────────────┴──────────────┴────────────┴───────────┴────────┘

TOTAL BOARD: 18 stories (TS-01–TS-18)
```

---

## 1. БАҒАНДАРДЫҢ ТҮСІНДІРУІ

### Backlog (Шындық Артқа Өндіктерінің нәтиненің)

**Мақсаты:** Жоспарлау алдында қызметтердің репозиторийі

**Статусы:**
- ✗ Шындық өндіргінде емес
- ✓ Negev буферінде (мүмкін өндіретін)

**WIP Лимиті:** ∞ (Артықты емес)

**Элементтері:**
- Sprint backlog болмаған
- Сөзбелгісі жоқ (prioritize емес)
- Өндіргін мерзімі анықталмаған

**Мысалы:**
- TS-09 (Admin Features) — 5 SP
- TS-10 (Advanced Search) — 8 SP
- TS-13 (AI Chatbot) — 13 SP

---

### Ready (Өндіргінге Дайын)

**Мақсаты:** Спринтте қосу үшін дайын, DoR деңгейінде

**Статусы:**
- ✓ Шындық өндіргінде
- ✓ Нақты сөзбелгіленген
- ✓ Өндіргін мерзімі анықталған

**WIP Лимиті:** 10 (Спринтте макс. 10 story)

**DoR (Definition of Ready) Критерийлері:**
1. ✓ User Story құрамасы толық (As a... I want... So that...)
2. ✓ Acceptance Criteria минимум 3 өндіктерінің нәтиненің
3. ✓ Шындықтарды берілді (Designer/Product Owner)
4. ✓ Story Point бағаланды (Poker session)
5. ✓ Тәуелсіздіктер анықталған (Dependencies)
6. ✓ Өндіргін мерзімі жүкті (Sprint start date)
7. ✓ Tech spike ысына (If needed)

**Мысалы:**
- TS-01 (Sign Up) — 3 SP
- TS-02 (Login) — 2 SP
- TS-03 (Catalog) — 5 SP

**DoR Контроллері:**
```
✓ TS-01: "User signs up with email/password"
  - AC1: Form validates required fields
  - AC2: Password hashed with bcrypt
  - AC3: Welcome email sent
✓ Story Point: 3 SP (confirmed)
✓ Dependencies: None
```

---

### In Progress (Өндіргінде)

**Мақсаты:** Нәзік өндіргін процесі

**Статусы:**
- ✓ Әзіршіл іске асады
- ✓ Код жаза ұлғарды
- ⏳ Шынайындағы тестсіз

**WIP Лимиті:** 3 (Максимум 3 story бір уақытта)

**Ережелері:**
- 1 әзіршіл = 1–2 story (максимум)
- Стресс блокирует басқасы
- Code push → Pull Request ауысу

**Мысалы:**
- TS-02 (Login) — 60% done
- TS-04 (Search) — 40% done
- TS-05 (Add to Cart) — 20% done

**Progress Tracking:**
```
TS-02: "POST /api/auth/login"
├─ Backend: ✓ Done (JWT generation)
├─ Frontend: 🟡 50% (Form validation)
├─ Database: ✓ Done (User lookup)
└─ Tests: ⏳ Not started
```

---

### In Review (Шынайындаушы)

**Мақсаты:** Code Review + Testing

**Статусы:**
- ✓ Code жазылған
- ⏳ Pull Request қолға ешек-ептіңіз
- ⏳ CI/CD pipeline ағымында

**WIP Лимиті:** 2 (Максимум 2 PR)

**Review Ережелері:**
- ✓ 2+ approval қажет (Code Review)
- ✓ CI/CD pipeline pass (Green)
- ✓ Conflict resolve (Merge ready)
- ✓ Test coverage > 70%

**Мысалы:**
- TS-03 (Catalog) — Pull Request #42
- TS-06 (Checkout) — Pull Request #43

**Review Template:**
```
PR #42: TS-03 Catalog GET endpoint
├─ Code review: ✓ Approved (2/2)
├─ CI/CD pipeline: 🟡 Running tests...
├─ Coverage: 72% ✓
├─ Conflicts: None
└─ Merge ready: ⏳ Waiting for CI
```

---

### Blocked (Блокирленген)

**Мақсаты:** Шындықтарды обстаулы себебке тосты

**Статусы:**
- ✗ Өндіргін тоқталды
- ⏳ Шындықты өндіргінді қалды
- ✓ Тәуелсіздіктерді ашты

**WIP Лимиті:** 2 (Максимум 2 story)

**Блокирлеу Ережелері:**
- ✓ Кешіреді белгіленеді (Red label)
- ✓ Шындықты себебі жазылған
- ✓ Шындықты иесі анықталған
- ✓ Шындықты мерзімі анықталған

**Мысалы:**
- TS-07 (Payment) — Blocked (Payment API not ready)
- TS-15 (Notifications) — Blocked (Email service issue)

**Blocked Details:**
```
TS-07: Payment Gateway Integration
├─ Reason: Stripe API credentials not provided
├─ Owner: PO (Mohammad)
├─ Waiting for: TS-15 (Email service setup)
├─ Estimated unblock: Апта 3
└─ Label: 🔴 blocked
```

---

### Done (Аяқталды)

**Мақсаты:** Спринтте аяқталған өндіктерінің нәтиненің

**Статусы:**
- ✓ Code merge ауыстырылды
- ✓ Test pass (100%)
- ✓ Production deployment ready
- ✓ Демо көрсетілді

**DoD (Definition of Done) Критерийлері:**
1. ✓ Код merge (main branch)
2. ✓ Unit test pass (> 70% coverage)
3. ✓ Integration test pass
4. ✓ Code review 2+ approval
5. ✓ CI/CD pipeline green
6. ✓ Documentation updated
7. ✓ Demo to PO (Sign-off)
8. ✓ Release notes added
9. ✓ Performance test passed
10. ✓ Security scan passed

**Мысалы:**
- TS-01 (Sign Up) — ✓ Done
- TS-02 (Login) — ✓ Done
- TS-04 (Search) — ✓ Done
- TS-05 (Add to Cart) — ✓ Done

**DoD Контроллері:**
```
✓ TS-01: Sign Up Complete
├─ Code merged: main branch ✓
├─ Tests: 85% coverage ✓
├─ CI/CD: ✓ Green pipeline
├─ Code review: 2 approvals ✓
├─ Demo: PO signed-off ✓
├─ Docs: Updated in Wiki ✓
├─ Security: Trivy scan ✓
└─ Release notes: Added ✓
```

---

## 2. WIP ЛИМИТТЕРІ

### Лимиттердің Мақсаты

Өндіргін барлығына құдыра құдыра болып қойту (Context switching)

```
                    Backlog
                       ↓
        ┌─────────────────────────┐
        │ Ready (WIP: 10)         │ ← Sprint planning
        │ [Max 10 stories]        │   максимум 10 выбираем
        └────────┬────────────────┘
                 ↓
        ┌─────────────────────────┐
        │ In Progress (WIP: 3)    │ ← Work in progress
        │ [Max 3 stories/dev]     │   1 dev = 1-2 stories
        └────────┬────────────────┘
                 ↓
        ┌─────────────────────────┐
        │ In Review (WIP: 2)      │ ← Code review
        │ [Max 2 PRs]             │   2 PRs параллель
        └────────┬────────────────┘
                 ↓
        ┌─────────────────────────┐
        │ Blocked (WIP: 2)        │ ← Waiting
        │ [Max 2 blocked]         │   тәуелсіздік
        └────────┬────────────────┘
                 ↓
                Done
```

### WIP Лимиттердің Есептеуі

```
1 Developer × 1-2 stories/dev = 1-2 In Progress
1 Developer × 2 PRs = 2 In Review
Throughput: 1.73 stories/апта
Sprint capacity: 1.73 × 2 апта = 3-4 stories/спринт
```

---

## 3. DoR (DEFINITION OF READY)

| Критерий | Түсініктеме | Тексеру әдісі |
|----------|-----------|--------------|
| **User Story** | As a [role] I want [feature] So that [benefit] | Story board |
| **Acceptance Criteria** | Min 3 AC (Given/When/Then) | Story board |
| **Story Point** | Poker session өндіргінде | Story board (SP field) |
| **Dependencies** | Анықталған + сортаның (Blocked) | Story board (Linked issues) |
| **Design** | UI mock немесе wireframe | Figma link |
| **Tech Spec** | API endpoint немесе DB schema | Attached docs |
| **Priority** | P0 (Critical), P1 (High), P2 (Medium) | Story board (Priority label) |
| **Owner** | Әзіршіл белгіленді | Assigned field |

---

## 4. DoD (DEFINITION OF DONE)

| Критерий | Түсініктеме | Тексеру әдісі |
|----------|-----------|--------------|
| **Code Complete** | Өндіргін мүлтік аяқталды | Code review |
| **Tests > 70%** | Unit + Integration test | Coverage report |
| **Code Review** | 2+ approval | GitHub PR |
| **CI/CD Green** | Pipeline pass | GitHub Actions |
| **Documentation** | API docs, User guide | Wiki updated |
| **Demo** | PO signed-off | Sprint demo |
| **Release Notes** | Changelog updated | CHANGELOG.md |
| **Performance** | Load test < 500ms | Performance test |
| **Security** | Trivy + SonarQube | Security scan |
| **No Regressions** | Previous tests pass | CI/CD pipeline |

---

## 5. SPRINTКЕ ҚҰРУ ЖӘНЕ ОҢДЕУ

### Sprint Planning

```
Апта 1 (пн 09:00):
1. Sprint goal: "Sign Up + Login + Catalog Browse"
2. Select ready stories (Max 10 stories, ~20 SP)
3. Estimate if needed
4. Assign to developers
5. Create PR templates
6. Set up monitoring

Selected for Sprint 1:
- TS-01 (Sign Up) — 3 SP — Marhullan
- TS-02 (Login) — 2 SP — Marhullan
- TS-03 (Catalog) — 5 SP — Marhullan
- TS-04 (Search) — 5 SP — QA assist
- TS-05 (Add to Cart) — 3 SP — Marhullan
- TS-06 (Checkout) — 3 SP — Backend dev
─────────────────────────
Total: 21 SP (Aggressive plan)
```

### Sprint Execution

```
Еденедік (пн–сб):
09:30 - Standup (15 мин)
        "Done yesterday → Doing today → Blockers"
10:00 - Development (5–6 сағ)
14:00 - Code review (1–2 сағ)
16:00 - Testing/debugging (1 сағ)

Апта (сд 17:00):
- Sprint review (Demo to PO)
- Retrospective (What went well/wrong)
- Sprint metrics (Velocity, Burndown)
```

---

## 6. ДОСКАНЫҢ ҚОЙЫНДАҒЫ МОНИТОРИНГ

### Еденедік Мониторинг

```bash
# GitHub Projects API үлкесінің есептеу (еденедік) — gh CLI пайдалану
gh project view --owner OWNER --number PROJECT_ID

# Немесе GitHub API ашылмасы:
gh api graphql -f owner='OWNER' -f number=PROJECT_ID -f query='
  query($owner:String!, $number:Int!) {
    organization(login: $owner) {
      projectV2(number: $number) {
        items(first: 100) {
          nodes {
            content { ... on Issue { title, state } }
          }
        }
      }
    }
  }
'

# Ескертпе: Токендер құжатқа жазылмайды. gh CLI өз құйындығында орындалады.
```

### Апталық Есептеу

| Метрика | Есептеу | Мақсаты |
|---------|--------|--------|
| Throughput | Done stories/апта | 1.73 stories |
| In Progress WIP | Average stories in progress | < 3 |
| Cycle Time | Days from Ready → Done | < 5 дней |
| Lead Time | Days from Backlog → Done | < 7 дней |
| Review cycle | Hours in Review | < 24 hours |

---

## 7. GITHUB PROJECTS ҚОЛДАНУ НҰСҚАУЛЫҒЫ

### Досканы құру

```
1. GitHub repo settings → Projects → New project
2. Select "Table" template
3. Add columns: Backlog, Ready, In Progress, In Review, Blocked, Done
4. Configure automation:
   - Pull request opened → In Review
   - Pull request merged → Done
   - Card moved → Update PR status
```

### Story құру

```
1. Issues tab → New issue
2. Title: "TS-01: User Sign Up"
3. Description: User story + AC
4. Labels: story, sprint-01, feature
5. Assignee: Developer
6. Project: Select TechStore MVP
7. Create issue
```

### Досканы жеделдеу

```
1. Projects tab → TechStore MVP
2. Drag story from Ready → In Progress (Start dev)
3. Drag PR from In Progress → In Review (Push code)
4. Drag PR from In Review → Done (Merge + deploy)
```

---

## 8. АҒЫЛШЫН ЕСЕПТЕУ

**GitHub Projects таблица:** 18 stories (TS-01–TS-18)
**Sprint 1:** Ready 10, In Progress 3, In Review 2, Blocked 2, Done 4
**Sprint 2:** Ready 8, In Progress 2, In Review 2, Blocked 1, Done 5

---

**Құжат нұсқасы:** 1.0  
**Өндіргін статусы:** Setup ready для GitHub Projects  
**Келесі:** Sprint 01 ұйымдастыру (Апта 1)
