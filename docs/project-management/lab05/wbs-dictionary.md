# WBS СӨЗДІГІ (WBS DICTIONARY)

**Дисциплина:** Управление IT-проектами  
**Зертханалық жұмыс:** №5  
**Жоба:** TechStore  
**Күні:** 27 қараша 2026 ж.

---

## ПІКIРІ

TechStore жобасының WBS сөздігі барлық еңбек пакеттерінің толық сипаттамасы болып табылады. Негіздік пакеттер R1 (MVP) және R2 (50% функционалды) аймақтарына сәйкес келеді.

---

## ҚОЙЫЛҒАН ПАКЕТ 1: ПАЙДАЛАНУ ФУНКЦИЯЛАРЫ — R1 (TS-01–TS-08)

### WBS ID: 2.1
**Жалпы сипаттамасы:** Пайдаланушылар үшін барлық негіздік функциялар: регистрация, авторизация, каталог, корзина, заказ және отслеживание.

**Нәтижелер (Deliverables):**
- Backend API (FastAPI): 8 endpoints (auth, catalog, cart, orders)
- Frontend (React): 5 страницы (Sign Up, Login, Catalog, Cart, Order Tracking)
- Database migrations (PostgreSQL)
- Unit tests (90% покрытие)

**Ресурстар (Resources):**
- Разработчик: 1 (Мархулан)
- Тестер: Встроенные автотесты
- DBA: Self-service (PostgreSQL scripts)

**Еңбек сыйымдылығы (Effort Estimate):**
- Разработка: 180 сағ (TS-01–TS-08 за 8 недель)
- Тестирование: 40 сағ
- Документация: 20 сағ
- **TOTAL: 240 сағ** (вместо исходных 250 сағ)

**Критерии приёмки (Acceptance Criteria):**
1. ✅ Все 8 User Stories завершены (TS-01–TS-08)
2. ✅ API end-to-end работает (happy path)
3. ✅ Performance: каталог < 2 сек
4. ✅ Security: bcrypt passwords, HTTPS, CSRF tokens
5. ✅ Unit тесты > 70%
6. ✅ Deployment guide готов

**Риск управление:**
- Риск: Payment gateway интеграция
- Смягчение: Mock API для тестирования
- Contingency: +20 сағ для troubleshooting

**Прерывистость (Dependencies):**
- На входе: Database schema (готово в ARCHITECTURE.md)
- На выходе: API specification для R2 Admin panel

---

## ҚОЙЫЛҒАН ПАКЕТ 2: АДМИНИСТРАТОРСКИЕ ФУНКЦИИ — R2 (50% от TS-09–TS-11)

### WBS ID: 2.2 (сокращено)
**Жалпы сипаттамасы:** 50% администраторских функций (управление товарами + управление заказами). AI Chatbot (TS-13) и мониторинг (TS-12) отложены на R3.

**Нәтижелер (Deliverables):**
- Admin API (FastAPI): 6 endpoints (product CRUD, order status update)
- Admin Dashboard (React): 2 страницы (Products, Orders)
- Role-based access control (RBAC)
- Integration tests

**Ресурстар (Resources):**
- Разработчик: 1 (Мархулан)
- QA: Встроенные тесты

**Еңбек сыйымдылығы (Effort Estimate):**
- Разработка: 50 сағ (сокращено с 100)
- Testing: 10 сағ
- Documentation: 5 сағ
- **TOTAL: 65 сағ** (вместо 120 полных)

**Критерии приёмки (Acceptance Criteria):**
1. ✅ TS-09 (Product Management) полностью
2. ✅ TS-11 (Order Management) полностью
3. ✅ RBAC работает (только admin может видеть)
4. ✅ Performance: admin queries < 500 мс
5. ✅ Audit logs для критических операций
6. ✅ User guide для администратора

**Риск управление:**
- Риск: Сложность RBAC
- Смягчение: Use JWT roles + database permissions
- Contingency: +10 сағ

**Прерывистость (Dependencies):**
- На входе: User authentication from R1 (TS-02)
- На выходе: Ready for monitoring integration

---

## ҚОЙЫЛҒАН ПАКЕТ 3: ДАННЫЕ МИГРАЦИЯ И ПОДГОТОВКА

### WBS ID: 1.4 (Новый пакет)
**Жалпы сипаттамасы:** Миграция данных из существующей системы TechStore, подготовка production базы данных, резервное копирование и recovery процедуры.

**Нәтижелер (Deliverables):**
- Migration scripts (PostgreSQL): для товаров, пользователей, заказов
- Data validation report
- Backup strategy (daily full + hourly incremental)
- Disaster recovery test результаты

**Ресурстар (Resources):**
- DBA/Разработчик: 1 (Мархулан)
- Database tools: PostgreSQL native

**Еңбек сыйымдылығы (Effort Estimate):**
- Migration script development: 15 сағ
- Data validation & testing: 10 сағ
- Backup configuration: 5 сағ
- **TOTAL: 30 сағ**

**Критерии приёмки (Acceptance Criteria):**
1. ✅ 80+ товаров успешно мигрированы
2. ✅ Data integrity check пройден (no duplicates, referential integrity)
3. ✅ Backup created & tested (restore drill пройден)
4. ✅ Performance baseline measured
5. ✅ Rollback plan документирован

**Риск управление:**
- Риск: Data loss during migration
- Смягчение: Test on staging first, full backup before production
- Contingency: +10 сағ для recovery testing

---

## ҚОЙЫЛҒАН ПАКЕТ 4: ОБУЧЕНИЕ И ДОКУМЕНТАЦИЯ

### WBS ID: 5.0 (Пересмотрено)
**Жалпы сипаттамасы:** Подготовка документации, пользовательского руководства, обучающих материалов и настройки для передачи в эксплуатацию.

**Нәтижелер (Deliverables):**
- API Documentation (OpenAPI/Swagger): все 14 endpoints
- Deployment Guide (для инфра-команды)
- User Manual (на казахском): регистрация, поиск, заказ
- Admin Training Materials: управление товарами, заказами
- Architecture diagram (C4 model)
- Troubleshooting guide

**Ресурстар (Resources):**
- Автор документации: 1 (Мархулан)
- Technical writer tools: Markdown, Swagger, draw.io

**Еңбек сыйымдылығы (Effort Estimate):**
- API documentation: 15 сағ
- User guides: 10 сағ
- Admin manuals: 8 сағ
- Deployment guide: 10 сағ
- **TOTAL: 43 сағ** (вместо 80 исходных)

**Критерии приёмки (Acceptance Criteria):**
1. ✅ API docs полные и актуальные
2. ✅ User guide протестирован (понятен для не-разработчика)
3. ✅ Admin guide включает все операции
4. ✅ Deployment guide шаг-за-шагом
5. ✅ Troubleshooting guide охватывает 10+ сценариев

**Риск управление:**
- Риск: Документация отстаёт от кода
- Смягчение: Docs-as-code (markdown in git), автоматическое swagger generation
- Contingency: +5 сағ для обновлений

---

## ҚОЙЫЛҒАН ПАКЕТ 5: ИНФРАСТРУКТУРА И CI/CD

### WBS ID: 3.0 (Упрощено)
**Жалпы сипаттамасы:** Docker контейнеризация, Jenkins pipeline для CI/CD, мониторинг базовых метрик. Terraform и advanced monitoring отложены на R3.

**Нәтижелер (Deliverables):**
- Docker Compose файл для 4 сервисов (frontend, backend, database, nginx)
- Dockerfile для frontend & backend
- Jenkinsfile для простого pipeline (build → test → deploy)
- Docker registry configuration
- Basic Prometheus monitoring (CPU, memory, response times)
- Deployment checklist

**Ресурстар (Resources):**
- DevOps/Разработчик: 1 (Мархулан)
- Tools: Docker, Jenkins, Prometheus

**Еңбек сыйымдылығы (Effort Estimate):**
- Docker setup: 20 сағ
- Jenkins pipeline: 25 сағ
- Monitoring setup: 10 сағ
- Testing & validation: 10 сағ
- **TOTAL: 65 сағ** (вместо 150 исходных)

**Критерии приёмки (Acceptance Criteria):**
1. ✅ Docker Compose поднимает все 4 сервиса
2. ✅ Jenkins pipeline работает (automated build, test, deploy)
3. ✅ Performance metrics собираются в Prometheus
4. ✅ Deployment за 1 команду (`docker-compose up`)
5. ✅ Logs централизованы и читаемы
6. ✅ Failover testing документирован

**Риск управление:**
- Риск: Docker networking issues
- Смягчение: Use docker-compose networks, test locally first
- Contingency: +10 сағ для debugging

**Примечание:** Terraform, Kubernetes, и автоскейлинг отложены на R3 (Phase 2).

---

## SUMMARY: ПАКЕТЫ И ПЛАНИРОВАНИЕ

| Пакет | WBS ID | Часов | Недель | Статус | Релиз |
|--------|--------|-------|--------|--------|-------|
| **1. Пайдалану функции** | 2.1 | 240 | 8 | ✅ R1 | Неделя 1–8 |
| **2. Admin функции (50%)** | 2.2 | 65 | 4 | ✅ R2 | Неделя 9–12 |
| **3. Миграция данных** | 1.4 | 30 | 2 | ✅ R1–R2 | Неделя 7–8 |
| **4. Документация** | 5.0 | 43 | 3 | ✅ R1–R2 | Неделя 8–11 |
| **5. Инфра & CI/CD** | 3.0 | 65 | 4 | ✅ R1–R2 | Неделя 1–5 |
| **Резерв (4%)** | — | 12 | — | ✅ — | Неделя 13–15 |
| **TOTAL** | — | **455** | — | ✅ | — |

---

## СОГЛАСОВАНИЕ С ЛЗ 3 И ЛЗ 4

### Финансовое согласование (ЛЗ 3):
- **Финансовая модель:** 1,500,000 ТҒ (разработка) = 600 часов @ 2,500 ТҒ/час
- **Скорректированный WBS:** 455 часов
- **Итого стоимость разработки:** 455 × 2,500 = **1,137,500 ТҒ** (−362,500 сэкономлено за счёт scope reduction)

### Требования согласование (ЛЗ 4):
- **Backlog import:** 18 User Stories
- **R1 (MVP):** TS-01–TS-08 (8 историй) → 240 часов
- **R2 (50%):** TS-09–TS-11 (3 истории полностью) → 65 часов
- **R3 (отложено):** TS-12–TS-18 (отложены на Phase 2) → 0 часов в текущем плане

---

**Құжат нұсқасы:** 1.0  
**Соңғы жаңарту:** 27 қараша 2026 ж.

