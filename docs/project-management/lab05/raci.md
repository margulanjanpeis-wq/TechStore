# RACI МАТРИЦА

**Дисциплина:** Управление IT-проектами  
**Зертханалық жұмыс:** №5  
**Жоба:** TechStore  
**Күні:** 27 қараша 2026 ж.

---

## RACI ЛЕГЕНДА

| Аббревиатура | Значение | Описание |
|--------------|----------|---------|
| **R** | Responsible | Выполняет работу (может быть несколько) |
| **A** | Accountable | Итоговая ответственность (ОДИН только) |
| **C** | Consulted | Консультируется (input provided) |
| **I** | Informed | Уведомляется (FYI) |

**Правило:** Каждая строка имеет РОВНО ОДИН "A" (accountable).

---

## RACI ПО АРТЕФАКТАМ

### RELEASE 1 (MVP) — TS-01–TS-08

| Артефакт | Мархулан | Преподаватель | Пользователи | GitHub | Статус |
|----------|----------|---------------|-------------|---------|--------|
| **TS-01: Регистрация (Backend)** | **A, R** | C | I | I | — |
| **TS-01: Регистрация (Frontend)** | **A, R** | C | C | I | — |
| **TS-02: Авторизация API** | **A, R** | C | I | I | — |
| **TS-02: Авторизация UI** | **A, R** | C | C | I | — |
| **TS-03: Каталог API** | **A, R** | C | I | I | — |
| **TS-03: Каталог UI** | **A, R** | C | C | I | — |
| **TS-04: Поиск/Фильтр** | **A, R** | C | C | I | — |
| **TS-05: Корзина (Add)** | **A, R** | C | C | I | — |
| **TS-06: Корзина (View)** | **A, R** | C | C | I | — |
| **TS-07: Оформление (Checkout)** | **A, R** | C | C | I | — |
| **TS-08: Отслеживание заказов** | **A, R** | C | C | I | — |
| **Database Schema R1** | **A, R** | I | I | I | — |
| **Unit Tests (R1)** | **A, R** | C | I | I | — |
| **Integration Tests (R1)** | **A, R** | C | I | I | — |
| **Data Migration Script** | **A, R** | I | I | I | — |
| **Data Migration Execute** | **A, R** | C | I | C (GitHub Actions) | — |
| **Backup & Recovery Plan** | **A, R** | C | I | I | — |
| **R1 Documentation** | **A, R** | C | I | I | — |
| **Docker Compose R1** | **A, R** | C | I | C (CI/CD) | — |
| **Jenkins Pipeline (Build)** | **A, R** | C | I | C (GitHub) | — |
| **R1 Release Decision** | R | **A** | C | I | — |

**Итоговый подсчёт R1:** 20 артефакт��в, 20× Мархулан=A, 20× Мархулан=R

---

### RELEASE 2 (ADMIN) — TS-09–TS-11

| Артефакт | Мархулан | Преподаватель | Администраторы | GitHub | Статус |
|----------|----------|---------------|----------------|---------|--------|
| **TS-09: Product CRUD API** | **A, R** | C | I | I | — |
| **TS-09: Product Admin UI** | **A, R** | C | C | I | — |
| **TS-10: User Management API** | **A, R** | C | I | I | — |
| **TS-10: User Management UI** | **A, R** | C | C | I | — |
| **TS-11: Order Management API** | **A, R** | C | I | I | — |
| **TS-11: Order Management UI** | **A, R** | C | C | I | — |
| **RBAC Implementation** | **A, R** | C | I | I | — |
| **Audit Logging** | **A, R** | C | I | I | — |
| **Database Migrations R2** | **A, R** | I | I | I | — |
| **Integration Tests (R2)** | **A, R** | C | I | I | — |
| **R2 Admin Documentation** | **A, R** | C | C | I | — |
| **Admin User Training Materials** | R | **A** | C | I | — |
| **R2 Release Decision** | R | **A** | C | I | — |
| **Deployment Plan R2** | **A, R** | C | I | C | — |
| **Rollback Procedure R2** | **A, R** | I | I | I | — |

**Итоговый подсчёт R2:** 15 артефактов, 13× Мархулан=A, 2× Преподаватель=A

---

### ИНФРАСТРУКТУРА И ОПЕРАЦИИ

| Артефакт | Мархулан | Преподаватель | Инфра-поддержка | GitHub | Статус |
|----------|----------|---------------|----------------|---------|--------|
| **Docker Compose Files** | **A, R** | C | C | I | — |
| **Docker Registry Setup** | **A, R** | C | C | I | — |
| **Dockerfile (Backend)** | **A, R** | C | I | I | — |
| **Dockerfile (Frontend)** | **A, R** | C | I | I | — |
| **Jenkins Configuration** | **A, R** | C | C | I | — |
| **Automated Tests Pipeline** | **A, R** | C | I | C | — |
| **Deployment Pipeline (dev)** | **A, R** | C | I | C | — |
| **Deployment Pipeline (staging)** | **A, R** | C | C | C | — |
| **Deployment Pipeline (prod)** | **A, R** | C | C | C (GitHub) | — |
| **Monitoring Configuration** | **A, R** | I | C | I | — |
| **Prometheus Setup** | **A, R** | I | C | I | — |
| **Alerting Rules** | **A, R** | I | C | I | — |
| **Log Aggregation (ELK)** | R | **A** | C | I | — |
| **Backup Strategy** | **A, R** | I | C | I | — |
| **Disaster Recovery Test** | **A, R** | C | C | I | — |

**Итоговый подсчёт ИНФРА:** 15 артефактов, 13× Мархулан=A, 1× Преподаватель=A

---

### УПРАВЛЕНИЕ И КОНТРОЛЬ КАЧЕСТВА

| Артефакт | Мархулан | Преподаватель | QA/Testing | GitHub | Статус |
|----------|----------|---------------|-----------|---------|--------|
| **Project Charter** | R | **A** | I | I | ✅ Готов |
| **WBS (Work Breakdown Structure)** | **A, R** | C | I | I | ✅ Готов |
| **Project Plan** | R | **A** | C | I | — |
| **Risk Register** | **A, R** | C | I | I | — |
| **Issue Log** | **A, R** | C | C | I | — |
| **Change Log** | **A, R** | C | I | I | — |
| **Status Reports (еженедельно)** | R | **A** | C | I | — |
| **Quality Metrics** | **A, R** | C | C | I | — |
| **Test Coverage Report** | **A, R** | C | I | I | — |
| **Performance Baseline** | **A, R** | C | I | I | — |
| **Security Assessment** | **A, R** | C | I | I | — |
| **User Acceptance Testing** | C | **A** | C | I | — |
| **Post-Implementation Review** | C | **A** | C | I | — |

**Итоговый подсчёт УПРАВЛЕНИЕ:** 13 артефактов, 7× Мархулан=A, 6× Преподаватель=A

---

## МАТРИЦА ПОЛНАЯ (CONSOLIDATED)

```
ВСЕГО АРТЕФАКТОВ: 58

Мархулан (Разработчик):
  ✓ R (Responsible): 50+ артефактов
  ✓ A (Accountable): 33 артефакта
  → Основная рабочая лошадка

Преподаватель (PM/Sponsor):
  ✓ R (Responsible): 10+ артефактов
  ✓ A (Accountable): 8 артефактов
  → Approvals, decisions, oversight

GitHub (CI/CD Infrastructure):
  ✓ R (Responsible): 8 артефактов
  ✓ A (Accountable): 0 артефактов
  → Supporting role

ПРАВИЛО ПРОВЕРКИ: Каждая строка имеет РОВНО ОДИН "A" ✅
```

---

## ОТВЕТСТВЕННОСТЬ ОПИСАНИЕ

### Мархулан Жанпейс — Разработчик

**Роли:**
- Backend разработчик (Python/FastAPI)
- Frontend разработчик (React/JavaScript)
- DevOps инженер (Docker, Jenkins)
- DBA (PostgreSQL)
- QA автоматизация (pytest, E2E tests)

**Ответственность (A):**
1. **Развитие кода:** TS-01–TS-11 (все истории)
2. **Тестирование:** Unit, integration, E2E tests
3. **Инфраструктура:** Docker, CI/CD pipeline, monitoring
4. **Данные:** Migration, backup, recovery
5. **Документация:** API docs, deployment guide
6. **Качество:** Code coverage, performance, security

**Accountability:** Итоговая ответственность за delivery

---

### Преподаватель — Project Manager / Sponsor

**Роли:**
- Project Manager (планирование, мониторинг)
- Sponsor (одобрение, ресурсы)
- Quality gate keeper (standards, compliance)
- Stakeholder представитель

**Ответственность (A):**
1. **Планирование:** WBS, release plan, risk management
2. **Одобрения:** Release decisions, change requests
3. **Контроль:** Status reports, quality metrics
4. **Обучение:** Admin training, documentation review
5. **Коммуникация:** Stakeholder updates, escalations

**Accountability:** Итоговая ответственность за соответствие требованиям

---

### GitHub (CI/CD Infrastructure)

**Роли:**
- Deployment pipeline
- Code repository
- Automated testing trigger
- Build artifact storage

**Ответственность (R):**
- Автоматический запуск тестов
- Build artifact creation
- Deployment to staging/production
- Artifact versioning

**Accountability:** Нет (инструмент, не решение maker)

---

## ESCALATION MATRIX

| Проблема | Первый уровень | Второй уровень | Третий уровень |
|---------|-----------------|-----------------|-----------------|
| Bug в коде | Мархулан (R) | Преподаватель (A) | — |
| Performance issue | Мархулан (R, A) | Преподаватель (C) | — |
| Security vulnerability | Мархулан (R, A) | Преподаватель (C) | — |
| Schedule delay > 2 дня | Мархулан (R) | Преподаватель (A) | Переплан scope |
| Requirement change | Мархулан (C) | Преподаватель (A) | Approve change |
| Resource unavailable | Мархулан (R) | Преподаватель (A) | Contingency plan |
| Infrastructure outage | GitHub (I) | Мархулан (R, A) | Преподаватель (C) |

---

## SCHEDULE NOTES

- **Еженедельный статус:** Мархулан отчитывается Преподавателю
- **Sprint review:** Пятница каждой недели (Мархулан + Преподаватель)
- **Release decision:** Преподаватель (Accountable), Мархулан (Recommend)
- **Post-mortem:** После каждого релиза (обучение)

---

**Құжат нұсқасы:** 1.0  
**Соңғы жаңарту:** 27 қараша 2026 ж.

