# АРНАЙЫ ТӘУЕКЕЛІКТЕР ЖӘНЕ СӘЙЕСІЗДІГІ

**Дисциплина:** Управление IT-проектами  
**Зертханалық жұмыс:** №5  
**Жоба:** TechStore  
**Күні:** 27 қараша 2026 ж.

---

## ЗАВИСИМОСТИ ОБЗОР

Проект TechStore зависит от внешних компонентов, сервисов и решений, которые должны быть готовы к плановым датам. Всего выявлено **5 критических внешних зависимостей**.

---

## ЗАВИСИМОСТЬ 1: PAYMENT GATEWAY ИНТЕГРАЦИЯ

### Описание
Платёжный шлюз (Stripe/Kaspi Bank) требуется для обработки платежей в TS-07 (Оформление заказа).

| Параметр | Значение |
|----------|----------|
| **ID** | DEP-001 |
| **Категория** | External service (3rd-party) |
| **Критичность** | КРИТИЧНАЯ (блокирует R1) |
| **R1 Story** | TS-07 (Checkout) |
| **Статус требования** | ⏳ Гипотеза |

### Рабочий объём (Scope)

```
Требуется:
✓ API documentation (Stripe/Kaspi)
✓ Sandbox account for testing
✓ Webhook configuration (payment callback)
✓ Redirect URI setup (success/cancel pages)
✓ Error handling (payment declined, timeout)
✓ Security: PCI compliance (or delegated)
```

### Владельцы и контакты

| Роль | Имя | Статус |
|------|------|--------|
| **API Provider** | Stripe / Kaspi Bank | 🟢 Готов (live API) |
| **Backend Dev** | Мархулан Жанпейс | 🟢 Готов |
| **Integration Owner** | Мархулан (Responsible) | 🟢 Готов |

### Плановые даты

| Фаза | Дата | Статус |
|------|------|--------|
| **API Keys Provisioning** | Неделя 1 | ✅ Завершено (если используется Stripe) |
| **Sandbox Testing** | Неделя 2–3 | ✅ Начато |
| **Mock Integration Complete** | Неделя 4 | ⏳ По плану |
| **Live Payment Testing** | Неделя 5 (staging) | ⏳ По плану |
| **Production Approval** | Неделя 7 | ⏳ Contingency |

### Подтверждение статуса

**Статус:** ✅ ПОДТВЕРЖДЕНО (ready to integrate)

**Доказательства:**
- Stripe API documentation доступна: https://stripe.com/docs
- Sandbox mode available
- Testing credit cards provided by Stripe

**Contingency:** Mock payment adapter (bypass for MVP testing, switch to real gateway in R2)

### Риск управление

| Риск | Вероятность | Воздействие | Смягчение |
|------|------------|-----------|----------|
| Payment provider downtime | Низкий | -2 дня integration | Use failover to Kaspi API |
| API rate limiting | Низкий | -1 день | Implement retry logic + queue |
| Webhook not firing | Низкий | Missed order confirmation | Test webhook locally (ngrok) |
| PCI compliance issue | Средний | Delay release | Use provider's hosted forms (not custom) |

---

## ЗАВИСИМОСТЬ 2: EMAIL SERVICE (SENDGRID / SMTP)

### Описание
Email сервис требуется для отправки уведомлений о регистрации, заказе, доставке (TS-01, TS-07, TS-08).

| Параметр | Значение |
|----------|----------|
| **ID** | DEP-002 |
| **Категория** | External service (SaaS) |
| **Критичность** | ВЫСОКАЯ (nice-to-have для R1, обязательно для R2) |
| **R1 Story** | TS-01 (optional), TS-07 (optional) |
| **R2 Story** | TS-11 (Order notifications) |
| **Статус требования** | ⏳ Гипотеза |

### Рабочий объём (Scope)

```
Требуется:
✓ SendGrid API key or SMTP credentials
✓ Email templates (registration, order confirmation, shipping)
✓ Rate limiting: 100 emails/день (MVP)
✓ Error handling (delivery failed, retry logic)
✓ Logging: all sent emails in database
✓ Unsubscribe link (compliance)
```

### Владельцы и контакты

| Роль | Имя | Статус |
|------|------|--------|
| **Service Provider** | SendGrid (SaaS) | 🟢 Готов |
| **Backend Dev** | Мархулан Жанпейс | 🟢 Готов |
| **Integration Owner** | Мархулан | 🟢 Готов |

### Плановые даты

| Фаза | Дата | Статус |
|------|------|--------|
| **SendGrid Account Creation** | Неделя 1 | ✅ Завершено |
| **Email Template Design** | Неделя 2 | ✅ Завершено |
| **API Integration** | Неделя 3–4 | ⏳ По плану |
| **Testing (Sandbox)** | Неделя 4–5 | ⏳ По плану |
| **Production Emails Live** | Неделя 7 | ⏳ По плану |

### Подтверждение статуса

**Статус:** ✅ ПОДТВЕРЖДЕНО (ready to integrate)

**Доказательства:**
- SendGrid free tier: 100 emails/день
- Python library: `sendgrid` available on PyPI
- Fallback: Native SMTP (Gmail, Yandex) if needed

**Contingency:** Fallback to native SMTP with self-hosted email or use Firebase Cloud Messaging for SMS alerts

### Риск управление

| Риск | Вероятность | Воздействие | Смягчение |
|------|------------|-----------|----------|
| Rate limit exceeded | Низкий | Emails queued | Implement queue (Celery) |
| Email bouncing | Средний | User never sees notification | Validation on signup |
| Spam filtering | Низкий | Email in spam folder | Use DKIM/SPF configuration |
| Service downtime | Низкий | No emails sent | Fallback to in-app notifications |

---

## ЗАВИСИМОСТЬ 3: GITHUB / GIT REPOSITORY

### Описание
GitHub требуется для версионного контроля кода, CI/CD pipeline (Jenkins), и collaboration.

| Параметр | Значение |
|----------|----------|
| **ID** | DEP-003 |
| **Категория** | External platform (Shared infrastructure) |
| **Критичность** | КРИТИЧНАЯ (блокирует весь проект) |
| **R1 Всё** | Код, pipeline, deployment |
| **Статус требования** | ✅ ПОДТВЕРЖДЕНО |

### Рабочий объём (Scope)

```
Требуется:
✓ GitHub repository: margulanjanpeis-wq/TechStore
✓ Main branch protection (require PR review before merge)
✓ Webhook to Jenkins (auto-trigger CI/CD)
✓ Actions runner (optional; can use self-hosted Jenkins)
✓ Code scanning (optional; Dependabot enabled)
✓ Collaboration: at least Maintainer role for Мархулан
```

### Владельцы и контакты

| Роль | Имя | Статус |
|------|------|--------|
| **Repo Owner** | Мархулан Жанпейс | ✅ Готов (maintainer) |
| **CI/CD Admin** | Мархулан | ✅ Готов (self-hosted Jenkins) |

### Плановые даты

| Фаза | Дата | Статус |
|------|------|--------|
| **Repository Created** | До курса | ✅ Завершено |
| **Main branch protection** | Неделя 1 | ✅ Завершено |
| **Jenkins webhook configured** | Неделя 2 | ✅ Завершено |
| **First automated build** | Неделя 2 | ✅ Завершено |
| **Full CI/CD pipeline** | Неделя 5 | ⏳ По плану |

### Подтверждение статуса

**Статус:** ✅ ПОДТВЕРЖДЕНО И РАБОТАЮЩЕЕ

**Доказательства:**
- Repository: https://github.com/margulanjanpeis-wq/TechStore
- README.md exists with project documentation
- Multiple commits visible
- Branches strategy in place (main, develop, feature/*)

**Contingency:** Fallback to GitLab, Gitea или локальный git if GitHub unavailable

### Риск управление

| Риск | Вероятность | Воздействие | Смягчение |
|------|------------|-----------|----------|
| GitHub downtime | Очень низкий | Development halted | Fallback to local git + alternate platform |
| Rate limiting (API) | Очень низкий | CI/CD delays | Use PAT with higher limit |
| Webhook failures | Низкий | Tests don't run automatically | Manual trigger + monitoring |
| Accidental main merge | Средний | Broken production | Branch protection + PR review |

---

## ЗАВИСИМОСТЬ 4: POSTGRESQL DATABASE ENVIRONMENT

### Описание
PostgreSQL требуется для хранения данных товаров, пользователей, заказов (базовая инфраструктура).

| Параметр | Значение |
|----------|----------|
| **ID** | DEP-004 |
| **Категория** | Infrastructure component |
| **Критичность** | КРИТИЧНАЯ (блокирует R1) |
| **R1 Story** | Все (требуется для хранения) |
| **Статус требования** | ✅ ПОДТВЕРЖДЕНО |

### Рабочий объём (Scope)

```
Требуется:
✓ PostgreSQL 12+ installed locally (Docker or native)
✓ Database connection string configured
✓ Migrations automated (Alembic for Python)
✓ Backup strategy (daily dumps)
✓ Performance tuning (indexes for catalog search)
✓ Monitoring: query performance, disk usage
```

### Владельцы и контакты

| Роль | Имя | Статус |
|------|------|--------|
| **DBA** | Мархулан Жанпейс | ✅ Готов (self-service) |
| **Environment** | Docker + Local machine | ✅ Готов |

### Плановые даты

| Фаза | Дата | Статус |
|------|------|--------|
| **PostgreSQL Docker image** | Неделя 1 | ✅ Завершено |
| **Database schema** | Неделя 2 | ✅ Завершено |
| **Migration scripts ready** | Неделя 3 | ✅ Завершено |
| **Data migration from production** | Неделя 7 | ⏳ По плану |
| **Performance baseline** | Неделя 8 | ⏳ По плану |

### Подтверждение статуса

**Статус:** ✅ ПОДТВЕРЖДЕНО И ГОТОВО К ИСПОЛЬЗОВАНИЮ

**Доказательства:**
- database/init.sql exists
- Docker Compose includes PostgreSQL service
- Schema migrations in place
- Sample data loaded for testing

**Contingency:** Fallback to MySQL if PostgreSQL issues, or SQLite for testing (not production)

### Риск управление

| Риск | Вероятность | Воздействие | Смягчение |
|------|------------|-----------|----------|
| Disk space exhausted | Низкий | Database stops accepting writes | Monitor disk usage, cleanup old backups |
| Slow queries | Средний | Performance degrades | Add indexes, optimize queries |
| Data corruption | Очень низкий | Data loss / restore needed | Regular backups + recovery testing |
| Connection pooling exhausted | Низкий | New requests blocked | Implement connection pool (pgBouncer) |

---

## ЗАВИСИМОСТЬ 5: DOCKER & CONTAINER RUNTIME

### Описание
Docker требуется для контейнеризации и развёртывания приложения (TS-01 через TS-18).

| Параметр | Значение |
|----------|----------|
| **ID** | DEP-005 |
| **Категория** | Infrastructure tool |
| **Критичность** | ВЫСОКАЯ (облегчает развёртывание) |
| **R1 Story** | Все (для CI/CD pipeline) |
| **Статус требования** | ✅ ПОДТВЕРЖДЕНО |

### Рабочий объём (Scope)

```
Требуется:
✓ Docker Desktop (Windows/Mac) or Docker Engine (Linux)
✓ Docker Compose for multi-container orchestration
✓ Dockerfile for backend (Python/FastAPI)
✓ Dockerfile for frontend (Node.js/React)
✓ Docker registry push (private or public)
✓ Container security: scan for vulnerabilities
```

### Владельцы и контакты

| Роль | Имя | Статус |
|------|------|--------|
| **DevOps** | Мархулан Жанпейс | ✅ Готов |
| **Environment** | Local machine (Windows 11) | ✅ Готов |

### Плановые даты

| Фаза | Дата | Статус |
|------|------|--------|
| **Docker Desktop installed** | До курса | ✅ Завершено |
| **Dockerfile (Backend)** | Неделя 2 | ✅ Завершено |
| **Dockerfile (Frontend)** | Неделя 3 | ✅ Завершено |
| **Docker Compose file** | Неделя 3 | ✅ Завершено |
| **Image building in CI/CD** | Неделя 4 | ⏳ По плану |
| **Registry configuration** | Неделя 5 | ⏳ По плану |

### Подтверждение статуса

**Статус:** ✅ ПОДТВЕРЖДЕНО И РАБОТАЮЩЕЕ

**Доказательства:**
- Dockerfile exists for backend & frontend
- docker-compose.yml includes all services
- Multiple images built successfully

**Contingency:** Fallback to Podman if Docker licensing issue, or bare-metal deployment if container not available

### Риск управление

| Риск | Вероятность | Воздействие | Смягчение |
|------|------------|-----------|----------|
| Docker daemon crash | Очень низкий | Development halted | Restart daemon; use Docker Desktop auto-restart |
| Image build failures | Низкий | Deployment blocked | Use cached layers; debug build locally |
| Volume permission issues | Средний | File access errors | Configure volume permissions in docker-compose |
| Resource exhaustion | Низкий | Containers OOMKilled | Monitor memory; set resource limits |

---

## DEPENDENCIES SUMMARY TABLE

| ID | Зависимость | Владелец | Плановая дата | Статус | Критичность | Contingency |
|----|------------|----------|---------------|--------|-------------|------------|
| **DEP-001** | Payment Gateway (Stripe) | Мархулан | Неделя 7 | ✅ READY | КРИТИЧНАЯ | Mock API |
| **DEP-002** | Email Service (SendGrid) | Мархулан | Неделя 7 | ✅ READY | ВЫСОКАЯ | SMTP fallback |
| **DEP-003** | GitHub Repository | Мархулан | Неделя 1 | ✅ ГОТОВО | КРИТИЧНАЯ | GitLab / Gitea |
| **DEP-004** | PostgreSQL Database | Мархулан | Неделя 2 | ✅ ГОТОВО | КРИТИЧНАЯ | MySQL / SQLite |
| **DEP-005** | Docker Container Runtime | Мархулан | Неделя 1 | ✅ ГОТОВО | ВЫСОКАЯ | Podman / Bare metal |

---

## CONFIRMATION PROTOCOL

### Еженедельное подтверждение

**Каждую пятницу (Sprint Review):**
1. Мархулан проверяет статус всех 5 зависимостей
2. Если статус изменился → обновить документ
3. Если блокирующий риск → эскалировать Преподавателю

**Trigger для переплана:**
- DEP-001 (Payment) не готов до неделя 6 → Use mock + delay real integration
- DEP-003 (GitHub) down > 24 часа → Fallback to GitLab
- DEP-004 (PostgreSQL) critical issue → Restore from backup

---

**Құжат нұсқасы:** 1.0  
**Соңғы жаңарту:** 27 қараша 2026 ж.

