# ҚҰЗЫРЕТТІЛІК КАРТАСЫ

**Дисциплина:** Управление IT-проектами  
**Зертханалық жұмыс:** №1  
**Жоба:** TechStore  
**Автор:** Мархулан Жанпейс  
**Күні:** 27 қараша 2026 ж.

---

## МАҚСАТ

TechStore жобасы негізінде автордың нақты құзыреттіліктерін анықтау. Тек жоба файлдарында расталған дағдылар қамтылады.

---

## АНАЛИЗ ПРИНЦИПТЕРІ

✅ **Қамтылады:**
- Жоба репозиторийінде бар файлдар
- Жазылған код және конфигурациялар
- Жасалған құжаттама
- Git тарихында көрінетін жұмыстар

❌ **Қамтылмайды:**
- Жобада жоқ технологиялар
- Генерацияланған немесе үлгі код
- Расталмаған тәжірибе
- Жоба контекстінен тыс дағдылар

---

## 1. БАҒДАРЛАМАЛАУ ТІЛДЕРІ

### Python
**Деңгей:** Расталған (жобада қолданылған)  
**Дәлелдер:**
- `backend/main.py` - 500+ жол FastAPI код
- `backend/models.py` - SQLAlchemy модельдері (6 модель)
- `backend/schemas.py` - Pydantic схемалары
- `backend/auth.py` - JWT аутентификация логикасы
- `backend/chatbot.py` - AI chatbot іске асыруы
- `backend/database.py` - Database байланысы
- `monitoring/telegram-bot/bot.py` - Telegram bot коды

**Қолданылған концепциялар:**
- FastAPI framework
- Async/await (chatbot.py)
- Type hints
- ORM (SQLAlchemy)
- Pydantic data validation
- JWT токендер

### JavaScript/JSX
**Деңгей:** Расталған (жобада қолданылған)  
**Дәлелдер:**
- `frontend/src/App.jsx` - React маршруттау
- `frontend/src/pages/*.jsx` - 10 бет компоненттері
- `frontend/src/components/*.jsx` - 4 компонент
- `frontend/src/store/*.js` - Zustand state management
- `frontend/src/api/axios.js` - HTTP клиент

**Қолданылған концепциялар:**
- React 18 (functional components)
- React Router
- Zustand (state management)
- Axios (HTTP requests)
- JSX синтаксисі

### SQL
**Деңгей:** Расталған  
**Дәлелдер:**
- `database/init.sql` - Schema анықтамалары
- `database/seed_*.sql` - Seed деректер
- 6 кестелер жасау
- 6 индекстер құру
- Triggers жасау
- Foreign keys және constraints

### Bash/Shell
**Деңгей:** Расталған  
**Дәлелдер:**
- `scripts/backup.sh` - Backup скрипті
- `scripts/restore.sh` - Restore скрипті
- `scripts/setup.sh` - Setup скрипті
- `nginx/generate-ssl.sh` - SSL генерация

---

## 2. ФРЕЙМВОРКТЕР ЖӘНЕ КІТАПХАНАЛАР

### Backend

| Технология | Деңгей | Дәлел файлы |
|-----------|--------|-------------|
| FastAPI | Расталған | backend/main.py (27 endpoints) |
| SQLAlchemy | Расталған | backend/models.py (6 моделей) |
| Pydantic | Расталған | backend/schemas.py |
| python-jose | Расталған | backend/auth.py (JWT) |
| Prometheus Client | Расталған | backend/main.py (metrics) |

### Frontend

| Технология | Деңгей | Дәлел файлы |
|-----------|--------|-------------|
| React | Расталған | frontend/src/App.jsx, 10 беттер |
| Vite | Расталған | frontend/vite.config.js |
| React Router | Расталған | frontend/src/App.jsx |
| Zustand | Расталған | frontend/src/store/*.js |
| Axios | Расталған | frontend/src/api/axios.js |

---

## 3. ДЕРЕКТЕР БАЗАЛАРЫ

### PostgreSQL
**Деңгей:** Расталған  
**Дәлелдер:**
- `database/init.sql` - Database schema
- 6 кестелер: users, categories, products, orders, order_items, cart
- 6 индекстер
- 4 triggers (updated_at)
- JSONB қолдануы (products.specifications)
- Foreign keys және constraints
- `backend/database.py` - SQLAlchemy байланысы

---

## 4. DEVOPS ЖӘНЕ ИНФРАҚҰРЫЛЫМ

### Docker
**Деңгей:** Расталған  
**Дәлелдер:**
- `docker-compose.yml` - 13 сервис конфигурациясы
- `backend/Dockerfile` - Python контейнері
- `frontend/Dockerfile` - Node контейнері
- `jenkins/Dockerfile` - Jenkins конфигурациясы
- `monitoring/telegram-bot/Dockerfile`
- Volumes, networks, healthchecks

### Nginx
**Деңгей:** Расталған  
**Дәлелдер:**
- `nginx/nginx.conf` - Толық конфигурация
- Reverse proxy орнату
- SSL/TLS конфигурациясы
- Rate limiting (2 zone)
- Security headers (10+)
- Gzip compression
- Static files caching

### CI/CD (Jenkins)
**Деңгей:** Ішінара расталған  
**Дәлелдер:**
- `Jenkinsfile` - 6 stages pipeline
- Validation стегі (іске асырылған)
- Code analysis
- Security check
- **Шектеулер:** Автоматты deployment жоқ

### Terraform
**Деңгей:** Расталған  
**Дәлелдер:**
- `terraform/main.tf` - Infrastructure as Code
- Docker resources (network, volumes, containers)
- `terraform/variables.tf`
- `terraform/outputs.tf`

---

## 5. МОНИТОРИНГ

### Prometheus
**Деңгей:** Расталған  
**Дәлелдер:**
- `monitoring/prometheus/prometheus.yml` - 5 scrape jobs
- `monitoring/prometheus/rules/alerts.yml` - 10 alert ережесі
- `backend/main.py` - Metrics implementation

### Grafana
**Деңгей:** Расталған  
**Дәлелдер:**
- `monitoring/grafana/dashboards/techstore.json` - Dashboard
- `monitoring/grafana/datasources/prometheus.yml`
- 5 панелдер

### Alertmanager
**Деңгей:** Расталған  
**Дәлелдер:**
- `monitoring/alertmanager/alertmanager.yml`
- Routing rules
- Inhibit rules
- Telegram webhook integration

---

## 6. ҚАУІПСІЗДІК

### Authentication & Authorization
**Деңгей:** Расталған  
**Дәлелдер:**
- `backend/auth.py` - JWT implementation
- Access token (15 мин)
- Refresh token (7 күн, httpOnly cookie)
- SHA256 + salt пароль хэштеу
- Token rotation
- Role-based access (admin)

### Network Security
**Деңгей:** Расталған  
**Дәлелдер:**
- `nginx/nginx.conf` - SSL/TLS конфигурациясы
- Security headers (10+)
- Rate limiting
- CORS конфигурациясы

---

## 7. AI/ML ИНТЕГРАЦИЯ

### OpenAI API
**Деңгей:** Расталған  
**Дәлелдер:**
- `backend/chatbot.py` - GPT-3.5 Turbo интеграциясы
- Rule-based fallback (12 ережелер)
- Context-aware responses
- Көп тілді қолдау
- Product search integration

---

## 8. ҚҰЖАТТАМА

### Markdown
**Деңгей:** Расталған  
**Дәлелдер:**
- 10+ markdown файлдар жазылған
- README.md (~400 жол)
- ARCHITECTURE.md, DEPLOYMENT.md, TESTING.md
- SECURITY.md, CONTRIBUTING.md
- CHANGELOG.md, FAQ.md, QUICKSTART.md
- AUDIT_REPORT_2026-11-27.md

### Техникалық құжаттама
**Деңгей:** Расталған  
**Дәлелдер:**
- API endpoints құжаттамасы
- Архитектура диаграммалары (ASCII)
- Орнату нұсқаулықтары
- Қауіпсіздік саясаты
- Тестілеу нұсқаулықтары

---

## 9. ТЕСТІЛЕУ

### pytest
**Деңгей:** Расталған (код жазылған)  
**Дәлелдер:**
- `tests/test_api.py` - 22 API тесті
- `tests/conftest.py` - Fixtures
- 5 test classes
- **Шектеу:** Іске қосылу нәтижелері растамаланбаған

---

## 10. VERSION CONTROL

### Git
**Деңгей:** Расталған  
**Дәлелдер:**
- `.gitignore` - Дұрыс конфигурацияланған
- 10+ commits (Git тарихы)
- Commit message форматтары
- Branch management (main)
- GitHub репозиторийі

---

## 11. ЖҰМСАҚ ДАҒДЫЛАР

### Құжаттама дағдылары
**Деңгей:** Расталған  
**Дәлелдер:**
- 10 толық құжаттама файлдары
- Қазақ тілінде жазылған
- Құрылымды және толық
- Мысалдармен

### Жоба құрылымдау
**Деңгей:** Расталған  
**Дәлелдер:**
- Логикалық қалта құрылымы
- Separation of concerns
- Configuration management
- Код ұйымдастыру

---

## 12. РАСТАЛМАҒАН ДАҒДЫЛАР

⚠️ **Жобада расталмаған:**

- **Kubernetes** - жобада жоқ
- **Redis** - қолданылмаған
- **Elasticsearch** - жобада жоқ
- **Message Queues** (RabbitMQ/Kafka) - жоқ
- **Microservices** - monolith архитектура
- **Mobile Development** - жоқ
- **Cloud Platforms** (AWS/Azure/GCP) - локальді орналастыру
- **Unit тесттері** - API тесттері ғана
- **E2E тестілеу** - жоқ
- **Нақты төлем gateway** - UI ғана

---

## 13. ҚҰЗЫРЕТТІЛІК ДЕҢГЕЙЛЕРІ

### Жоғары деңгей (жобада толық іске асырылған)
- Python + FastAPI
- React + Vite
- PostgreSQL
- Docker + Docker Compose
- Nginx
- Prometheus + Grafana
- Git
- Markdown құжаттама

### Орташа деңгей (ішінара іске асырылған)
- Jenkins CI/CD (validation стегі ғана)
- Terraform (базалық конфигурация)
- pytest (тесттер жазылған, нәтижелер жоқ)
- OpenAI API (негізгі интеграция)

### Негізгі деңгей (минималды қолданылған)
- Bash скрипттері (3 файл)
- Telegram Bot (webhook ғана)
- Alertmanager (конфигурация ғана)

---

## 14. ТЕХНИКАЛЫҚ СТАТИСТИКА

**Жазылған код жолдары (шамалас):**
- Python: ~3,500 жол
- JavaScript/JSX: ~4,000 жол
- SQL: ~600 жол
- Bash: ~200 жол
- YAML/JSON: ~1,500 жол
- Markdown: ~3,000 жол

**Файлдар саны:**
- Python файлдары: 15+
- React компоненттері: 20+
- SQL скрипттері: 7
- Конфигурация файлдары: 25+
- Құжаттама файлдары: 10

---

## 15. ҚОРЫТЫНДЫ

### Негізгі күшті жақтары

1. **Full-stack әзірлеу** - Backend (Python/FastAPI) + Frontend (React)
2. **DevOps практикалары** - Docker, Nginx, Monitoring
3. **Database дизайн** - PostgreSQL schema, indexes, relationships
4. **Құжаттама** - Толық және құрылымды
5. **Қауіпсіздік** - JWT, SSL, Rate limiting
6. **Мониторинг** - Prometheus, Grafana, Alerts

### Дамыту бағыттары

1. **CI/CD** - Автоматты deployment қосу
2. **Тестілеу** - Unit тесттер және E2E тестілеу
3. **Cloud** - Kubernetes, cloud platforms
4. **Масштабтау** - Redis, Message queues
5. **Мобильді** - React Native/Flutter

---

## 16. НАРЫҚ ТАЛАПТАРЫМЕН САЛЫСТЫРУ

**Дереккөз:** 10 вакансия (HH.kz, 27.11.2026) - PM/PO лауазымдары  
**Талдау күні:** 27 қараша 2026 ж.

### ТОП-10 нарық талаптары

| № | Талап | Жиілік | TechStore-да | Статус |
|---|-------|--------|--------------|--------|
| 1 | Ағылшынша тілі | 80% | ⚠️ | Расталмаған |
| 2 | Орысша тілі | 70% | ✅ | Құжаттама жазылған |
| 3 | Agile/Scrum | 50% | ❌ | Артефактілер жоқ |
| 4 | Жоғары білім | 40% | ⚠️ | Расталмаған |
| 5 | Команда басқару | 30% | ❌ | Жеке жоба |
| 6 | API (REST) | 20% | ✅ | 27 endpoints жасалған |
| 7 | SQL/Database | 20% | ✅ | PostgreSQL schema |
| 8 | UML/BPMN | 20% | ❌ | ASCII ғана, UML жоқ |
| 9 | Stakeholder management | 20% | ❌ | Жеке жоба |
| 10 | Құжаттама | 20% | ✅ | 10 markdown файлдар |

### Нақты расталған сәйкестіктер

**Техникалық іс-әрекеттер (код жазылған):**
- ✅ REST API құру (backend/main.py)
- ✅ SQL schema дизайн (database/init.sql)
- ✅ Құжаттама жазу (10 .md файлдар)

**Расталмаған:** Кодтың авторлығы, AI көмегінің деңгейі белгісіз.

### Критикалық алшақтықтар

❌ **Расталмаған тәжірибе:**
- Agile/Scrum артефактілері
- Jira/MS Project құралдары
- Команда басқару
- Stakeholder management
- Budget planning

⚠️ **Жобада бар, бірақ авторлық белгісіз:**
- Python/FastAPI коды (AI генерациясы мүмкін)
- React компоненттері (AI генерациясы мүмкін)
- SQL schema (AI генерациясы мүмкін)

✅ **Нақты расталған іс-әрекеттер:**
- 10 markdown құжаттама файлдарын жазу
- Git commit history (7 ай)
- Жоба құрылымын жасау

### 15 апталық дамыту жоспары

**Апта 1-3: Agile/Scrum негіздері**
- Scrum Guide оқу
- PSM I сертификат дайындығы
- TechStore үшін sprint planning жасау (ретроспективті)
- User stories жазу практикасы

**Апта 4-6: PM құралдары**
- Jira тегін аккаунт ашу
- TechStore backlog-ін Jira-ға көшіру
- Confluence құжаттама жасау
- Kanban/Scrum board орнату

**Апта 7-9: UML/BPMN**
- PlantUML/Draw.io үйрену
- TechStore архитектурасын UML-да сурет салу
- BPMN process flows (order processing)
- Technical documentation жаңарту

**Апта 10-12: Басқару симуляциялары**
- Online кейс-стадилер шешу
- TechStore үшін stakeholder map құру
- Communication plan жасау
- Risk register дайындау

**Апта 13-15: Портфолио толтыру**
- TechStore жобасын PM тұрғысынан қайта құжаттау
- Project charter жасау
- Lessons learned құжаты
- GitHub README-ді PM focus-пен жаңарту

### Қосымша ұсыныстар

**Қысқа мерзімді (1-3 апта):**
- TechStore үшін ретроспективті sprint plan жасау
- Product backlog құру (user stories)
- Burndown chart қосу

**Орта мерзімді (4-9 апта):**
- MS Project немесе Jira тәжірибесі
- Екінші жобада команда тәжірибесі (open-source contribution)
- UML диаграммаларды қосу

**Ұзақ мерзімті (10-15 апта):**
- Scrum Master сертификаты (PSM I)
- Нақты командада PM/BA тәжірибесі (intern/volunteer)
- Stakeholder communication portfolio

---

## 17. ШЕКТЕУЛЕР

⚠️ **Вакансия іріктеу шектеулері:**
- Тек HH.kz агрегаторы қолданылды
- PM/PO лауазымдары (Developer емес)
- 10 вакансия ғана (шағын іріктеу)
- Алматы/Астана қалалары басым
- Дата: 27.11.2026 (уақытша snapshot)

⚠️ **TechStore жобасы шектеулері:**
- Жеке жоба (команда тәжірибесі жоқ)
- Академиялық контекст (нақты бизнес емес)
- 7 айлық жоба (мамыр-қараша 2026)
- Production тәжірибесі расталмаған

---

## ЕСКЕРТУ

⚠️ Бұл құзыреттілік картасы тек TechStore жобасы негізінде жасалған. Автордың басқа жобалардағы немесе тәжірибесіндегі дағдылар қамтылмаған.

---

**Құжат нұсқасы:** 2.0  
**Соңғы жаңарту:** 27 қараша 2026 ж.  
**Негіз:** TechStore жобасы (Git: 2 мамыр 2026 - 27 қараша 2026)  
**Нарық талдауы:** HH.kz вакансиялары (27.11.2026, n=10)
