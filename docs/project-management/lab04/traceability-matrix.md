# ТРАССИРОВКА МАТРИЦА

**Дисциплина:** Управление IT-проектами  
**Зертханалық жұмыс:** №4  
**Жоба:** TechStore  
**Күні:** 27 қараша 2026 ж.

---

## МАТРИЦА ОБЗОР

Матрица трассировки связывает:
- **Stakeholder интересы** → 
- **Деловые требования** → 
- **User Stories** → 
- **NFR (нефункциональные требования)** → 
- **Release планы** → 
- **Acceptance criteria** → 
- **Testing сценарии**

---

## STAKEHOLDER → REQUIREMENT MAPPING

| Stakeholder | Роль | Интересы | Деловые требования | Stories | NFR | Релиз |
|------------|------|----------|------------------|---------|-----|-------|
| **Марху­лан Жанпейс** | Разработчик/Автор | Успешное завершение проекта | BR-01: MVP завершен | TS-01–TS-08 | NFR-P-01, NFR-Q-01 | R1 |
| **Преподаватель** | Методический контроль | Качество обучения | BR-02: Код quality ≥ 70% | TS-01–TS-18 | NFR-M-01, NFR-R-01 | R1–R3 |
| **Пользователи (AЖ-47)** | Конечные потребители | Удобный интерфейс | BR-03: Быстрый поиск < 2 сек | TS-03, TS-04 | NFR-P-02, NFR-U-01 | R1 |
| **B2B Клиенты (потенциал)** | Деловые партнеры | API интеграция | BR-04: REST API | TS-14 | NFR-C-01, NFR-C-02 | R3 |
| **Инфра сервис** | Операции | Система надежность | BR-05: 99% uptime | TS-12 | NFR-A-01, NFR-S-01 | R2 |
| **GitHub Platform** | Код хост | Успешное развертывание | BR-06: CI/CD pipeline | — | NFR-M-04, NFR-C-03 | R2 |

---

## BUSINESS REQUIREMENTS → USER STORIES

| BR ID | Деловое требование | User Stories | Статус |
|-------|-----------------|---------------|--------|
| **BR-01** | MVP завершен (базовая функциональность) | TS-01–TS-08 | 🔴 Must (R1) |
| **BR-02** | Код quality ≥ 70% | TS-01–TS-18 | 🟠 Should (R2) |
| **BR-03** | Быстрый поиск и фильтр (< 2 сек) | TS-03, TS-04 | 🔴 Must (R1) |
| **BR-04** | Администраторские функции | TS-09–TS-11 | 🟠 Should (R2) |
| **BR-05** | Мониторинг и оповещения | TS-12, TS-13 | 🟠 Should (R2) |
| **BR-06** | API документация | TS-14 | 🟡 Could (R3) |
| **BR-07** | E2E тестирование | TS-15 | 🟡 Could (R3) |
| **BR-08** | Пользовательские профили | TS-16–TS-18 | 🟡 Could (R3) |

---

## USER STORIES → NFR MAPPING

### R1 (MVP) — TS-01 до TS-08

| User Story | NFR Performance | NFR Security | NFR Reliability | NFR Usability |
|-----------|-----------------|--------------|-----------------|---------------|
| **TS-01: Регистрация** | NFR-P-03: < 3 сек | NFR-Q-01: bcrypt | NFR-R-02: data integrity | NFR-U-01: mobile |
| **TS-02: Вход** | NFR-P-01: < 2 сек | NFR-Q-02: HTTPS | NFR-R-01: < 0.1% error | NFR-U-01: mobile |
| **TS-03: Каталог** | NFR-P-02: < 2 сек | NFR-Q-03: SQL injection safe | NFR-R-03: idempotency | NFR-U-02: responsive |
| **TS-04: Поиск** | NFR-P-02: < 2 сек | NFR-Q-03: SQL injection safe | NFR-R-01: < 0.1% error | NFR-U-01: mobile |
| **TS-05: Корзина** | NFR-P-01: < 2 сек | NFR-Q-05: CSRF token | NFR-R-02: data sync | NFR-U-01: mobile |
| **TS-06: Просмотр корзины** | NFR-P-01: < 2 сек | NFR-Q-04: XSS prevention | NFR-R-02: accuracy | NFR-U-01: mobile |
| **TS-07: Оформление** | NFR-P-03: < 3 сек | NFR-Q-02: HTTPS; NFR-Q-01: hash | NFR-R-02: transaction safe | NFR-U-04: clear errors |
| **TS-08: Отслеживание** | NFR-P-01: < 2 сек | NFR-Q-05: CSRF | NFR-R-01: accurate status | NFR-U-01: mobile |

### R2 (ADMIN) — TS-09 до TS-13

| User Story | NFR Performance | NFR Scalability | NFR Security | NFR Monitoring |
|-----------|-----------------|-----------------|--------------|-----------------|
| **TS-09: Управление товаров** | NFR-P-04: < 500 мс | NFR-S-01: 100+ users | NFR-Q-05: access control | NFR-R-01: audit log |
| **TS-10: Управление пользователей** | NFR-P-04: < 500 мс | NFR-S-01: 100+ users | NFR-Q-05: access control | NFR-R-01: audit log |
| **TS-11: Управление заказов** | NFR-P-04: < 500 мс | NFR-S-02: 1000+ items | NFR-Q-05: access control | NFR-R-02: data consistency |
| **TS-12: Мониторинг** | NFR-P-04: < 500 мс | NFR-S-01: 100+ users | — | NFR-A-01: 99% uptime |
| **TS-13: AI Chatbot** | NFR-P-04: < 500 мс | NFR-S-01: 100+ users | — | NFR-R-01: response accuracy |

### R3 (ADVANCED) — TS-14 до TS-18

| User Story | NFR Maintainability | NFR Compatibility | NFR Usability |
|-----------|---------------------|-------------------|---------------|
| **TS-14: API документация** | NFR-M-02: docs ready | NFR-C-03: Framework 1.1+ | NFR-U-02: browser support |
| **TS-15: E2E тестирование** | NFR-M-01: 70%+ coverage | NFR-C-04: React 17+ | NFR-U-02: browser support |
| **TS-16: Профиль пользователя** | NFR-M-03: PEP 8 style | NFR-C-04: React 17+ | NFR-U-01: mobile friendly |
| **TS-17: Email уведомления** | NFR-M-02: docs | NFR-C-02: PostgreSQL 12+ | NFR-U-04: clear messages |
| **TS-18: Экспорт отчетов** | NFR-M-01: test coverage | NFR-C-04: React 17+ | NFR-U-02: responsive export |

---

## RELEASE ПЛАНИРОВАНИЕ С ТРАССИРОВКОЙ

### RELEASE 1 (MVP) — НЕДЕЛЯ 1–8

| Компонент | Stories | NFR | Stakeholder | Status |
|-----------|---------|-----|------------|--------|
| **User Management** | TS-01, TS-02 | Security, Usability | Мархулан + Пользователи | 🔴 Must |
| **Catalog & Search** | TS-03, TS-04 | Performance, Usability | Пользователи | 🔴 Must |
| **Shopping Cart** | TS-05, TS-06 | Reliability, Usability | Пользователи | 🔴 Must |
| **Checkout** | TS-07 | Security, Performance | Пользователи + B2B | 🔴 Must |
| **Order Tracking** | TS-08 | Reliability, Usability | Пользователи | 🔴 Must |

**R1 Acceptance Gates:**
- ✅ All stories DONE (automated + manual test)
- ✅ Performance < 2 sec (Lighthouse > 90)
- ✅ Security scan clean (no critical CVE)
- ✅ Usability tested (mobile + desktop)
- ✅ Documentation ready
- ✅ Deployment guide prepared

---

### RELEASE 2 (ADMIN) — НЕДЕЛЯ 9–13

| Компонент | Stories | NFR | Stakeholder | Status |
|-----------|---------|-----|------------|--------|
| **Admin Panel** | TS-09–TS-11 | Scalability, Security | Преподаватель + Инфра | 🟠 Should |
| **Monitoring** | TS-12 | Availability, Performance | Инфра + Преподаватель | 🟠 Should |
| **AI Support** | TS-13 | Maintainability | Пользователи | 🟠 Should |

**R2 Acceptance Gates:**
- ✅ Admin panel functional
- ✅ Load test passed (100 concurrent users)
- ✅ Monitoring alerts working
- ✅ Backup & recovery tested
- ✅ Training materials ready

---

### RELEASE 3 (ADVANCED) — НЕДЕЛЯ 14–20 (отложено)

| Компонент | Stories | NFR | Stakeholder | Status |
|-----------|---------|-----|------------|--------|
| **API & Integration** | TS-14 | Compatibility, Maintainability | B2B Клиенты | 🟡 Could |
| **Testing & QA** | TS-15 | Maintainability, Reliability | Преподаватель | 🟡 Could |
| **User Enhancements** | TS-16–TS-18 | Usability, Compatibility | Пользователи | 🟡 Could |

**R3 Acceptance Gates (если выполняется):**
- API documentation complete
- E2E coverage > 85%
- Performance baseline established
- User feedback incorporated

---

## ACCEPTANCE CRITERIA ТРАССИРОВКА

### TS-01: Регистрация

| Acceptance Criteria | NFR | Test Method | Test Data |
|-------------------|-----|------------|-----------|
| Email validation | NFR-Q-01, NFR-Q-04 | Unit test | test@example.com, invalid@, special chars |
| Password strength | NFR-Q-01 | Unit test | weak: "123", strong: "Aa1!@#$" |
| Duplicate prevention | NFR-R-02 | Integration test | Register twice same email |
| Response time < 3 sec | NFR-P-03 | Performance test | Load test 50 concurrent |
| Mobile UI responsive | NFR-U-01 | Manual test | Chrome DevTools mobile |

### TS-03: Каталог

| Acceptance Criteria | NFR | Test Method | Test Data |
|-------------------|-----|------------|-----------|
| Load 80+ products | NFR-S-02 | Performance test | Full database |
| Search < 2 sec | NFR-P-02 | Performance test | Query "monitor", "CPU" |
| Filter by category | NFR-P-02 | Functional test | Category: laptops, desktop |
| Pagination working | NFR-R-01 | Functional test | Page 1→2→3 navigation |
| Mobile responsive | NFR-U-02 | Manual test | iPad, iPhone viewport |

### TS-07: Оформление

| Acceptance Criteria | NFR | Test Method | Test Data |
|-------------------|-----|------------|-----------|
| CSRF protection | NFR-Q-05 | Security test | Burp Suite CSRF check |
| HTTPS required | NFR-Q-02 | Manual test | Check certificate |
| Data encrypted | NFR-Q-01 | Code review | bcrypt + TLS verify |
| Payment integration | NFR-R-02 | Integration test | Stripe/Kaspi mock API |
| Order persisted | NFR-R-02 | Database test | Query database post-checkout |

---

## TESTING STRATEGY ПО NFR

### Security Testing (NFR-Q):

```
Инструмент: OWASP ZAP, Burp Suite
Сценарии:
  ✓ SQL Injection: ' OR '1'='1 (TS-03, TS-04)
  ✓ XSS Payload: <script>alert('xss')</script> (TS-06)
  ✓ CSRF: Form submission from другой domain (TS-07)
  ✓ Auth bypass: tamper JWT token (TS-02)
Ответственность: Code review (pre) + SAST scan (CI/CD)
```

### Performance Testing (NFR-P):

```
Инструмент: JMeter, Lighthouse, NewRelic
Сценарии:
  ✓ Single user: Page load < 2 sec (TS-03)
  ✓ 100 concurrent: Search < 2 sec (TS-04)
  ✓ Stress: 1000 users, fail gracefully (TS-05)
  ✓ Spike: Sudden 10x traffic (Checkout)
Ответственность: Performance engineer (weekly)
```

### Reliability Testing (NFR-R):

```
Инструмент: pytest, database consistency checks
Сценарии:
  ✓ Error handling: Invalid inputs (TS-01)
  ✓ Data integrity: Transaction rollback (TS-07)
  ✓ Duplicate handling: Idempotent retry (TS-05)
  ✓ Backup recovery: Restore from snapshot (TS-11)
Ответственность: QA + DBA (monthly)
```

### Usability Testing (NFR-U):

```
Инструмент: Chrome DevTools, BrowserStack, User feedback
Сценарии:
  ✓ Mobile responsive: iPhone 12, iPad Pro (TS-03)
  ✓ Browser support: Chrome, Firefox, Safari (TS-02)
  ✓ Error messages: Clear 1-2 lines (TS-07)
  ✓ Accessibility: WCAG Level A (TS-01)
Ответственность: UX/Product team (bi-weekly)
```

---

## TRACEABILITY MATRIX — ПОЛНЫЙ СПИСОК

| BR | Story | NFR | R1 | R2 | R3 | Test | Stakeholder |
|----|-------|-----|----|----|----|----|-------------|
| BR-01 | TS-01–TS-08 | P-01,Q-01,R-01,U-01 | ✅ | — | — | Manual+Auto | Мархулан |
| BR-02 | TS-01–TS-18 | M-01,M-03,R-01 | — | ✅ | — | SAST | Преподаватель |
| BR-03 | TS-03,TS-04 | P-02,U-01 | ✅ | — | — | Perf | Пользователи |
| BR-04 | TS-09–TS-11 | Q-05,S-01,R-01 | — | ✅ | — | Integration | Преподаватель |
| BR-05 | TS-12,TS-13 | A-01,P-04,R-01 | — | ✅ | — | Monitoring | Инфра |
| BR-06 | TS-14 | M-02,C-01 | — | — | 🟡 | Docs | B2B |
| BR-07 | TS-15 | M-01,R-01 | — | — | 🟡 | E2E | Преподаватель |
| BR-08 | TS-16–TS-18 | U-01,C-04 | — | — | 🟡 | UAT | Пользователи |

---

## ОБНОВЛЕНИЕ МАТРИЦЫ

**Частота обновления:** Еженедельно после sprint review

**Триггеры пересмотра:**
1. Новое требование → добавить row в BR
2. User Story prioritize → update Stakeholder column
3. NFR fail → add item в Testing column
4. Release date slip → update R1/R2/R3 columns

**Ответственность:** Product Owner + PMO

---

**Құжат нұсқасы:** 1.0  
**Соңғы жаңарту:** 27 қараша 2026 ж.

