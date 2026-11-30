# RELEASE ПЛАН

**Дисциплина:** Управление IT-проектами  
**Зертханалық жұмыс:** №5  
**Жоба:** TechStore  
**Күні:** 27 қараша 2026 ж.

---

## RELEASE ПЛАНИРОВАНИЕ ОБЗОР

Три инкремента спланированы для укладывания в доступную capacity (322 часа чистой):

```
RELEASE 1 (MVP)      RELEASE 2 (Admin)     RESERVE
Неделя 1–8           Неделя 9–13          Неделя 14–15
240 часов            65 часов             12 часов + резерв миграции
TS-01–TS-08          TS-09–TS-11          Contingency
99% вероятность      95% вероятность      Testing, fixes
завершения за 15нед  завершения за 15нед
```

---

## RELEASE 1: MVP (MINIMUM VIABLE PRODUCT)

### Обзор

| Показатель | Значение |
|-----------|----------|
| **Временной диапазон** | Неделя 1–8 (8 недель) |
| **User Stories** | TS-01–TS-08 (8 историй) |
| **Story Points** | 26 points (avg 1.73 points/неделя) |
| **Еңбек сыйымдылығы** | 240 часов |
| **Еденедік capacity** | 16–14 часов/неделя (1–2 история) |
| **Вероятность завершения** | 99% (ЛЗ 6 прогноз P95 за 8 недель) |
| **Критерий успеха** | Все 8 историй DONE + deployment |

### Stories и часовая оценка

| Story | Название | SP | Часов | Неделя | Статус |
|-------|----------|----|----|--------|--------|
| **TS-01** | Регистрация | 3 | 50 | 1–2 | Backlog |
| **TS-02** | Авторизация | 2 | 40 | 2–3 | Backlog |
| **TS-03** | Каталог | 5 | 80 | 3–4 | Backlog |
| **TS-04** | Поиск | 3 | 50 | 4–5 | Backlog |
| **TS-05** | Корзина (добавить) | 3 | 40 | 5–6 | Backlog |
| **TS-06** | Корзина (просмотр) | 3 | 30 | 6–7 | Backlog |
| **TS-07** | Оформление | 5 | 50 | 7–8 | Backlog |
| **TS-08** | Отслеживание | 2 | 30 | 8 | Backlog |
| **Data Migration** | — | — | 30 | 7–8 | Backlog |
| **Documentation** | API docs, User guide | — | 20 | 7–8 | Backlog |
| **TOTAL** | | **26** | **370** | | |

**Примечание:** 370 часов включает backend (180ч) + frontend (100ч) + тесты (40ч) + доки (20ч) + миграция (30ч). Вмещается в еженедельный capacity 14–16 часов.

### Acceptance Criteria для R1

| Критерий | Описание | Проверка |
|----------|---------|---------|
| **User Management** | TS-01, TS-02 работают (регистрация, вход) | Integration test passed |
| **Catalog** | TS-03, TS-04 работают (80+ товаров, поиск < 2сек) | Performance test: Lighthouse > 90 |
| **Shopping** | TS-05, TS-06, TS-07 работают (корзина, оплата) | E2E happy path test |
| **Order Tracking** | TS-08 работает (статус отслеживание) | Manual test + email notification |
| **Performance** | Все страницы < 2 сек | Chrome DevTools audit |
| **Security** | HTTPS, bcrypt, CSRF tokens | OWASP ZAP scan clean |
| **Data Migration** | 80+ товаров перенесены | Query verification |
| **Documentation** | API docs + user guide | Manual review |
| **Deployment** | Все работает в Docker | docker-compose up успех |
| **Testing** | > 70% coverage | pytest-cov report |

### Deployment plan для R1

```
1. Merge в main branch (GitHub)
2. Jenkins pipeline запуск:
   a. Build Docker images
   b. Run unit tests
   c. Run integration tests
   d. Push to registry
3. Deploy в production:
   a. docker-compose pull
   b. docker-compose up -d
   c. Run smoke tests
   d. Verify endpoints
4. Backup database
5. Send notification to stakeholders
```

---

## RELEASE 2: ADMIN FEATURES (50% функциональности)

### Обзор

| Показатель | Значение |
|-----------|----------|
| **Временной диапазон** | Неделя 9–13 (5 недель) |
| **User Stories** | TS-09, TS-10, TS-11 (3 полностью) |
| **Skipped Stories** | TS-12 (Мониторинг), TS-13 (Chatbot) → R3 |
| **Story Points** | 15 points |
| **Еңбек сыйымдылығы** | 65 часов |
| **Еденедік capacity** | 12 часов/неделя |
| **Вероятность завершения** | 95% (ЛЗ 6 прогноз за 15 недель) |
| **Критерий успеха** | Admin panel functional + RBAC |

### Stories и часовая оценка

| Story | Название | SP | Часов | Неделя | Статус |
|-------|----------|----|----|--------|--------|
| **TS-09** | Product Management | 5 | 30 | 9–10 | Backlog |
| **TS-10** | User Management | 5 | 20 | 10–11 | Backlog |
| **TS-11** | Order Management | 5 | 15 | 11–12 | Backlog |
| **Documentation** | Admin guide | — | 10 | 12–13 | Backlog |
| **Testing** | Integration tests | — | 10 | 13 | Backlog |
| **TOTAL** | | **15** | **85** | | |

**Примечание:** R2 использует 65 часов из 85 из-за переиспользования R1 компонентов (auth, database, frontend framework).

### Acceptance Criteria для R2

| Критерий | Описание | Проверка |
|----------|---------|---------|
| **Product Management** | TS-09: Create, Edit, Delete товаров | Admin console test |
| **User Management** | TS-10: Ban, role assignment | User table verification |
| **Order Management** | TS-11: Update status, fulfill orders | Order workflow test |
| **RBAC** | Только администраторы видят админ-панель | Access control test |
| **Performance** | Admin queries < 500 мс | Database slow query log |
| **Audit logs** | Все админ-операции логируются | Log file review |
| **Documentation** | Admin guide готов | UAT с admin user |
| **Backward compatibility** | R1 функции работают | Regression test suite |

### Deployment plan для R2

```
1. Database migration (добавить admin_role column)
2. Merge R2 branch в main
3. Jenkins pipeline запуск
4. Blue-green deployment (R1 work while R2 deploy)
5. Run smoke tests (R1 + R2)
6. Admin training (если ручная передача)
7. Rollback plan prepared
```

---

## RELEASE 3: RESERVED (ОТЛОЖЕНО НА ФАЗУ 2)

### Skipped для текущего плана

| Story | Название | Причина | Плановый срок |
|-------|----------|---------|--------------|
| **TS-12** | Мониторинг (Prometheus/Grafana) | Высокая сложность, low priority | Phase 2 (неделя 20+) |
| **TS-13** | AI Chatbot | NLP требует специалиста | Phase 2 (неделя 25+) |
| **TS-14** | API documentation (OpenAPI) | Начинается в R1-R2 docs | Phase 2 (integration) |
| **TS-15** | E2E тестирование (Selenium) | Доступны базовые тесты | Phase 2 (enhancement) |
| **TS-16** | User profile | Low priority, R1 covers basic | Phase 2 (nice-to-have) |
| **TS-17** | Email notifications (advanced) | Basic notifications in R1 | Phase 2 (opt-in) |
| **TS-18** | Report export | Admin function, low usage | Phase 2 (batch job) |

### R3 Contingency план

```
ЕСЛИ R1 завершена рано (< неделя 8):
  → Начать TS-12 (мониторинг) или TS-13 (chatbot)
  → Или усилить тестирование (E2E с Cypress)

ЕСЛИ R2 завершена рано (< неделя 13):
  → Добавить TS-16 (user profile) или TS-17 (email)
  → Или оптимизировать производительность

ЕСЛИ задержка > 1 неделя:
  → Отложить R2 TS-10 (user mgmt) на R3
  → Оставить только TS-09 (products) + TS-11 (orders)
  → Пересчитать прогноз (ЛЗ 6)
```

---

## TIMELINE И CAPACITY ПЛАНИРОВАНИЕ

### Еженедельный Capacity

| Неделя | Лекции | Практика | Доступни | Story | Hours | Статус |
|--------|--------|----------|----------|-------|-------|--------|
| 1–3 | 6/нед | 6/нед | 16/нед | TS-01, TS-02 | 20 | ✅ OK |
| 4–6 | 6/нед | 6/нед | 16/нед | TS-03, TS-04 | 20 | ✅ OK |
| 7–9 | 6/нед | 4/нед | 14/нед | TS-05, Migrn | 20 | ✅ OK |
| 10–12 | 6/нед | 2/нед | 12/нед | TS-06, TS-07 | 20 | ✅ OK |
| 13–15 | 10/нед | 2/нед | 12/нед | TS-08, R2 | 25 | ✅ OK |

### Sprint Planning

**Sprint 1 (Неделя 1–2): TS-01, TS-02**
- Goals: User auth working (backend + frontend)
- Hours: 20/32 (database schema, JWT, login UI)
- Velocity: 1–2 stories/неделя

**Sprint 2 (Неделя 3–4): TS-03, TS-04**
- Goals: Catalog & search working
- Hours: 20/32 (pagination, filtering, indexing)
- Velocity: 1–2 stories/неделя

**Sprint 3 (Неделя 5–6): TS-05, TS-06**
- Goals: Shopping cart working
- Hours: 20/32 (cart state, pricing calc, UI)
- Velocity: 1–2 stories/неделя

**Sprint 4 (Неделя 7–8): TS-07, TS-08, Миграция, Доки**
- Goals: Checkout, order tracking, production ready
- Hours: 25/40 (payment integration, order status, migration, docs)
- Velocity: Heavy sprint; buffer for issues
- **R1 RELEASE CANDIDATE**

**Sprint 5 (Неделя 9–13): TS-09, TS-10, TS-11, Доки**
- Goals: Admin panel working
- Hours: 20/60 (R2 dev + R1 support + fixes)
- Velocity: Lower due to R1 support burden
- **R2 RELEASE**

**Sprint 6 (Неделя 14–15): Reserve & Testing**
- Goals: Stabilization, bug fixes, contingency
- Hours: 24/40 (buffer for issues found during integration testing)
- Velocity: Testing & fixes

---

## RISK & CONTINGENCY

### Риски Release 1

| Риск | Вероятность | Воздействие | Смягчение |
|------|------------|-----------|----------|
| Payment gateway integration delay | Средний | -10 дней | Mock payment API |
| Performance issue на large catalog | Низкий | -5 дней | Database indexing early |
| Security vulnerability found | Низкий | -7 дней | OWASP testing early (неделя 5) |
| Data migration fails | Низкий | -3 дня | Test migration script on staging |

### Риски Release 2

| Риск | Вероятность | Воздействие | Смигчение |
|------|------------|-----------|----------|
| RBAC complexity | Средний | -5 дней | Use framework (Flask-Principal) |
| R1 bugs during R2 | Высокий | -7 дней | 20% capacity for R1 fixes |
| Admin user training missing | Низкий | -2 дня | Pre-prepared user guide |

### Contingency Hours

- **10 часов** для R1 bug fixes (неделя 8–10)
- **10 часов** для R2 bug fixes (неделя 13–14)
- **12 часов** general reserve (неделя 14–15)
- **TOTAL CONTINGENCY: 32 часа**

---

## ACCEPTANCE GATES

### Gate 1: R1 Ready (конец неделя 8)

```
✓ All TS-01–TS-08 DONE
✓ Automated tests > 70% pass
✓ Manual E2E happy path passed
✓ Performance baseline measured
✓ Security scan clean
✓ Deployment guide validated
✓ Sign-off from Product Owner
```

### Gate 2: R2 Ready (конец неделя 13)

```
✓ All TS-09, TS-10, TS-11 DONE
✓ RBAC functional & tested
✓ R1 regression tests passed
✓ Admin documentation completed
✓ Training materials prepared (если нужно)
✓ No critical bugs in known issues list
✓ Sign-off from Product Owner
```

### Gate 3: Production Release (неделя 14)

```
✓ All acceptance gates passed
✓ Backup created & verified
✓ Rollback plan tested
✓ Monitoring configured
✓ Support contacts defined
✓ Post-deployment checklist completed
```

---

## MONITORING И ADJUSTMENT

**Еженедельный мониторинг (Sprint Review):**
1. Velocity comparison vs baseline (1.73 stories/неделя)
2. Burndown chart review
3. Issue triage (bugs, blockers, nice-to-have)
4. Capacity adjustment если отклонение > 20%

**Triggers для replanning:**
- Velocity падает < 1.0 story/неделя
- Критический bug требует > 10 часов fix
- External dependency delay > 1 неделя
- Requirement change от stakeholder

**Escalation:**
- Задержка > 1 неделя → Notify Product Owner
- Задержка > 2 недели → Replan R3 или reduce R2 scope

---

**Құжат нұсқасы:** 1.0  
**Соңғы жаңарту:** 27 қараша 2026 ж.

