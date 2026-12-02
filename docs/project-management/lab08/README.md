# ЛЗ 8: ОПЕРАЦИЯЛЫҚ ЖОСПАРЛАУ ЖӘНЕ ӨНДІРГІН ИНТЕГРАЦИЯСЫ

**Дисциплина:** Басқару IT-жобалары | **Нұсқасы:** 1.0 | **Күні:** 27 қараша 2026

---

## ҚҰНДЫРУ ТҮСІНІКТЕМЕСІ

Осы README-де ЛЗ 8-ге келтіру өндіктерінің нәтиненің біріктіген талуы, орындалғандар мен орнату/мониторинг ақындарын көрсетеді.

### Құджат Құрылымы

```
docs/project-management/lab08/
├─ README.md ← Осы файл (Интеграция + Setup)
├─ sow.md (Statement of Work)
├─ sla-slo-sli.md (Операциялық талаптар)
├─ hosting-comparison.md (VPS/AWS/On-premise талдау)
├─ budget-notebook.py (Ескі бюджет модель)
└─ ARTIFACTS (ЛЗ 1–7)
   ├─ lab01/ — Project Card, Competency Map
   ├─ lab03/ — Financial Model, TCO
   ├─ lab04/ — Product Backlog, User Stories
   ├─ lab05/ — WBS, Release Plan
   ├─ lab07/ — RAID Log, Top 5 Risks
   └─ ...
```

---

## ЖОБА ИНТЕГРАЦИЯСЫ

### ЛЗ 3: ҚАРЖЫЛЫҚ АНАЛИЗІ → ЛЗ 8: БЮДЖЕТ

**Өндіргін Өндіктерінің Нәтиненің:**

| Параметр | ЛЗ 3 | ЛЗ 8 | Түсініктеме |
|----------|------|------|-----------|
| **TCO 36 ай** | 6,100,000 ТҧГ | 6,100,000 ТҧГ | Өндіргін емес |
| **Еденедік** | 170,000 ТҧГ | 170,000 ТҧГ | VPS (Hetzner) |
| **ROI** | 137.2% | 137.2% | Өндіргін емес |
| **NPV** | 6,588,561 ТҧГ | 6,588,561 ТҧГ | Өндіргін емес |
| **Payback** | 18 ай | 18 ай | Өндіргін емес |

**budget-detailed.csv талдау (Расталған деректер — ЛЗ 7 EMV есептеу):**

```csv
Апта 1: Еңбек 290K + Инфра 85K + Лицензия 30K + Резерв 927K = 1,332K ₸
Апта 2: Еңбек 290K + Инфра 170K + Лицензия 50K + Резерв 927K = 1,437K ₸
...
Апта 12: Еңбек 195K + Инфра 170K + Лицензия 50K + Резерв 309K = 724K ₸
──────────────────────────────────────────────────────────
Еңбек (12 ай): 3,095,000 ₸
Инфра (12 ай): 1,955,000 ₸ (жаңартылған VPS сценарий)
Лицензиялар (12 ай): 590,000 ₸
Резервсіз: 5,640,000 ₸
Тәуекел резерв (ЛЗ 7): 5,563,250 ₸
ЖАЛПЫ БЮДЖЕТ: 11,203,250 ₸
```

**Өндіргін Өндіктерінің Нәтиненің:**

- ✓ Еңбек шығысының тұрақтылығы (R1 апта 1–8 жоғары, R2 апта 9–12 төмен)
- ✓ Инфрақұрылымның масштабтану (Docker 85K апта 1 + VPS 170K апта 2–12)
- ✓ Тәуекел резервінің ТҚ бөлінісі (Апта 1–3 жоғары риск 50%, Апта 4–12 төмен риск 50%)

---

### ЛЗ 4: ТАЛАПТАР → ЛЗ 8: DEFERRED FUNCTIONALITY

**User Stories Трейс:**

| ЛЗ 4 Story | ЛЗ 5 Task | ЛЗ 6 Estimate | ЛЗ 8 Release | Статусы |
|-----------|----------|----------------|-------------|---------|
| TS-01 | 2.1.1 | 50 сағ | R1 | ✓ Апта 2 |
| TS-02 | 2.1.1 | 20 сағ | R1 | ✓ Апта 2 |
| TS-03 | 2.1.2 | 80 сағ | R1 | ✓ Апта 4 |
| TS-05–07 | 2.1.3 | 80 сағ | R1 | ⏳ Апта 6–8 |
| TS-09–11 | 2.2.1–2 | 70 сағ | R2 | ⏳ Апта 9–12 |
| TS-13 | 2.3 | 80 сағ | R3 | ⏳ Апта 13–15 |

**Out of Scope R1:**
- ✗ AI Chatbot (TS-13) → R3
- ✗ Payment Gateway (3D Secure) → Mock payment
- ✗ Kubernetes orchestration → Docker Compose

---

### ЛЗ 5: WBS ЧАСЫ → ЛЗ 8: CAPACITY PLANNING

**WBS Пакеттер Түзетпе:**

| Пакет | ЛЗ 5 Сағ | ЛЗ 8 Allocation | Статусы |
|-------|---------|-----------------|---------|
| 1.0 Project Management | 60 | 20% (12 сағ/апта) | ✓ |
| 2.0 Feature Development | 450 | 50% (25 сағ/апта) | ⏳ |
| 3.0 Infrastructure | 150 | 15% (7.5 сағ/апта) | ✓ |
| 4.0 Security | 100 | 10% (5 сағ/апта) | ⏳ |
| 5.0 Documentation | 80 | 10% (5 сағ/апта) | ⏳ |
| 6.0 Deployment | 60 | 5% (2.5 сағ/апта) | ⏳ |
| **TOTAL** | **900** | **100%** | ✓ |

**Capacity Constraint:**
- Available: 310 сағ (R1 + R2 + 50% infra)
- Planned: 310 сағ (perfect fit)
- Buffer: 12 сағ (4% резерв)

---

### ЛЗ 7: RAID LOG → ЛЗ 8: MITIGATION ACTIONS

**Top 5 Risks Рәсім Хилай:**

| Риск | ЛЗ 7 Pre-Mortem | ЛЗ 8 Action | Owner | Апта |
|------|-----------------|-----------|-------|------|
| **R02:** Өндіру қырсығы | FastAPI білік аз | FastAPI docs (8 сағ) | Әзіршіл | 1 |
| **R20:** Деректер ақындау | .env leak GitHub | Gitleaks + .gitignore | DevOps | 1 |
| **R06:** Deployment қателері | Docker issues | Docker local test | DevOps | 2 |
| **R18:** Test покрытісінің жоқ | Регрессия | Pytest setup + fixtures | Әзіршіл | 3 |
| **R09:** React компоненттер | Tailwind CSS білік | Storybook + UI kit | Frontend | 2 |

**EMV Мониторинг:**

```
Total EMV: 0.60 + 0.60 + 0.55 + 0.55 + 0.50 = 2.80
Risk Reserve: 6,108,850 ТҧГ (20% labor)
Contingency: 2 апта (резерв мерзімі)
```

**Trivia: RAID Log мониторинг ежемесячно**

---

## ОРЫНДАЛҒАНДАР (Deliverables Checklist)

### ЛЗ 1–2: Негіздік Басқару ✓

```
✓ Project Card (жоба анықтамасы)
✓ Competency Map (өндіргін өндіктерінің нәтиненің)
✓ Failed Project Analysis (сабақтар)
✓ Delivery Model Comparison (Hybrid гибрид)
✓ Workspace Guide (GitHub Projects)
```

### ЛЗ 3: Қаржылық Негіздер ✓

```
✓ Financial Model (36 ай)
✓ TCO Analysis (6.1M ТҧГ)
✓ ROI Calculation (137.2%)
✓ Sensitivity Analysis
✓ Business Case
✓ Sponsor Presentation
```

### ЛЗ 4: Талаптар ✓

```
✓ Product Backlog (18 stories)
✓ User Stories (TS-01–TS-18)
✓ Acceptance Criteria
✓ NFR (Performance, Security)
✓ Stakeholders Map
✓ Communication Plan
✓ Traceability Matrix
```

### ЛЗ 5: Жоспарлау ✓

```
✓ WBS (900 сағ, 6 пакеттер)
✓ WBS Dictionary
✓ Release Plan (R1, R2, R3)
✓ Dependencies Map
✓ RACI Matrix
✓ Capacity Planning (310 сағ)
```

### ЛЗ 6: Болжам ✓

```
✓ Planning Poker (50 SP)
✓ Monte Carlo Simulation (1000 iterations)
✓ Forecast Report (P50: 310 сағ)
✓ Deterministic Comparison
✓ Throughput Analysis
```

### ЛЗ 7: Тәуекел Басқару ✓

```
✓ RAID Log (20 risks + 8 assumptions + 4 issues)
✓ Top 5 Risks (Pre-Mortem Analysis)
✓ Risk Matrix (Probability × Impact)
✓ Risk Reserve (6.1M ТҧГ)
✓ Mitigation Backlog
✓ Compliance Checklist
✓ Security Scanning (Trivy + SonarQube)
```

### ЛЗ 8: Операциялық Жоспарлау 🟡

```
✓ hosting-comparison.md (VPS/AWS/On-premise)
✓ budget-results.csv (Budget summary + breakdown)
✓ midterm-checklist.md (ЛЗ 1–7 progress)
✓ sow.md (Statement of Work)
✓ sla-slo-sli.md (Service Level Objectives)
🟡 README.md (Integration + Setup) ← OSYIN FAIL
```

---

## ОРНАТУ АҚЫНДАРЛАРЫ (Setup Instructions)

### 1. Өндіргін Инфраструктурасын Өндіргін

#### Апта 1: Базалық Өндіргін

```bash
# 1.1 Git репозиторийін іске асу
git clone https://github.com/user/techstore.git
cd techstore
git checkout -b development

# 1.2 Python окружение
python3.11 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# 1.3 Зависимостей
pip install -r backend/requirements.txt
pip install -r backend/requirements-dev.txt  # pytest, black, pylint

# 1.4 Node.js окружение
cd frontend
npm install
npm install -D tailwindcss

# 1.5 Database өндіргін
cd database
createdb techstore
psql techstore < init.sql

# 1.6 Environment файлы
cp backend/.env.example backend/.env
# Edit backend/.env:
# - DATABASE_URL=postgresql://user:pass@localhost:5432/techstore
# - SECRET_KEY=your-secret-key-here (use: python -c "import secrets; print(secrets.token_urlsafe(32))")
# - ENVIRONMENT=development
```

#### Апта 2: Docker Өндіргін

```bash
# 2.1 Docker Compose өндіргін
docker-compose -f docker-compose.yml build

# 2.2 Контейнерлер іске асу
docker-compose up -d

# 2.3 Database миграция (контейнерінде)
docker-compose exec backend alembic upgrade head

# 2.4 Мониторинг
docker-compose logs -f

# 2.5 Сақтау
docker-compose down
docker system prune -a  # Cleanup
```

### 2. Мониторинг Ақындарлары (Monitoring Setup)

#### 2.1 Prometheus Өндіргін

```yaml
# prometheus.yml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'techstore-api'
    static_configs:
      - targets: ['localhost:8000']
  - job_name: 'postgresql'
    static_configs:
      - targets: ['localhost:9187']
```

```bash
# Docker контейнер іске асу
docker-compose exec prometheus prometheus --config.file=/etc/prometheus/prometheus.yml
```

#### 2.2 Grafana Құрас

```bash
# Access: http://localhost:3000
# Default: admin/admin

# Dashboard import:
1. Settings → Data Sources → Add Prometheus
2. URL: http://prometheus:9090
3. Import dashboard ID: 3662 (PostgreSQL) + 1860 (Node Exporter)
```

#### 2.3 Мониторинг Өлшемдері (SLI)

| Өндіктерінің нәтиненің | Өлшем | Құралдар | Жиілік |
|---------|-------|---------|--------|
| Catalog Load Time | histogram_quantile(0.95, http_request_duration_seconds) | Prometheus | еденедік |
| API Latency (P95) | < 500ms | Grafana dashboard | еденедік |
| Availability | (200+304) / (200+304+500+503) | Alertmanager | еденедік |
| Error Rate | rate(http_requests_total{status=~"5.."}[5m]) | Grafana | еденедік |

---

## TESTING АҚЫНДАРЛАРЫ

### 1. Unit Test (Backend)

```bash
# Өндіргін
cd backend
pytest --cov=. --cov-report=html

# Нәтиже: htmlcov/index.html
# Target: > 70% coverage
```

**Тест Пакеттері:**

```python
# tests/test_auth.py
def test_user_signup():
    response = client.post("/api/auth/signup", json={
        "email": "test@example.com",
        "password": "securepass123"
    })
    assert response.status_code == 201

# tests/test_catalog.py
def test_get_products():
    response = client.get("/api/products?limit=10")
    assert response.status_code == 200
    assert len(response.json()) <= 10
```

### 2. Integration Test (Selenium)

```bash
# Өндіргін
pip install selenium
python -m pytest tests/integration/

# Test suite:
# 1. User signup + login
# 2. Browse catalog + filter
# 3. Add to cart + checkout
# 4. Order status tracking
```

### 3. Performance Test (Locust)

```bash
# Өндіргін
pip install locust
locust -f tests/performance/locustfile.py --host=http://localhost:8000 --users=100 --spawn-rate=10

# Target:
# - Add to cart: < 500ms @ 100 concurrent users
# - Catalog: < 2s @ 100 concurrent users
```

---

## CONTINUOUS INTEGRATION / DEPLOYMENT

### 1. GitHub Actions Pipeline

```yaml
# .github/workflows/ci-cd.yml
name: CI/CD Pipeline

on:
  push:
    branches: [main, development]
  pull_request:
    branches: [main, development]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          pip install -r backend/requirements-dev.txt
      
      - name: Lint (pylint)
        run: |
          pylint backend/main.py backend/models.py
      
      - name: Format check (black)
        run: |
          black --check backend/
      
      - name: Type check (mypy)
        run: |
          mypy backend/
      
      - name: Security scan (bandit)
        run: |
          bandit -r backend/ -f json -o bandit-report.json
      
      - name: Unit test
        run: |
          pytest backend/tests/ --cov=backend
      
      - name: Build Docker image
        run: |
          docker build -f backend/Dockerfile -t techstore:latest .
```

### 2. Deployment Checklist

**Production Deployment Алдында:**

```
Pre-deployment:
✓ All tests pass (> 70% coverage)
✓ Code review 2+ approvals
✓ Staging environment tested
✓ Database backup created (pg_dump)
✓ Rollback plan documented

Deployment:
✓ Blue-green deployment
✓ Health check (8000/health → 200)
✓ Smoke test (catalog GET, auth POST)
✓ Monitor error rate < 0.5%

Post-deployment:
✓ Verify all endpoints respond
✓ Check CloudWatch logs
✓ Confirm SLI metrics
```

---

## МОНИТОРИНГ ҚОЛ ЖҮРГІ (Monitoring Procedures)

### 1. Еденедік Мониторинг (Daily)

```bash
# 1. API health check
curl -X GET http://localhost:8000/health

# 2. Database connection
psql -U techstore -d techstore -c "SELECT 1"

# 3. Memory usage
docker stats --no-stream

# 4. Error logs
docker-compose logs --tail=100 backend | grep ERROR

# 5. Prometheus scrape
curl -s http://localhost:9090/api/v1/query?query=up
```

### 2. Апталық Есептеу (Weekly)

```
1. SLI Dashboard Review (Grafana)
   - Availability: 99.0% target
   - Latency P95: < 500ms target
   - Error rate: < 0.5% target

2. Performance Report
   - Slow queries (> 1s)
   - High CPU usage periods
   - Memory leaks trends

3. Risk Log Review
   - Triaged new issues
   - Risk status updates
   - Mitigation actions

4. Team Sync
   - Blockers discussion
   - Upcoming changes
   - Budget burn rate
```

### 3. Апталық Масштабтау (Monthly)

```
1. Capacity Planning
   - Forecast next month usage
   - Scale resources if needed

2. Cost Analysis
   - Actual vs. budgeted spend
   - Optimization opportunities

3. Security Review
   - Vulnerability scan results
   - Patch management
   - Access control audit

4. Release Planning
   - Completed features
   - Next sprint priorities
```

---

## ҚҰЖАТ МИГРАЦИЯСЫ (Documentation)

### API Documentation (OpenAPI 3.0)

```yaml
# openapi.yaml
openapi: 3.0.0
info:
  title: TechStore API
  version: 1.0.0
paths:
  /api/products:
    get:
      summary: Get all products
      parameters:
        - in: query
          name: limit
          schema:
            type: integer
            default: 10
      responses:
        200:
          description: Product list
```

### Deployment Guide

```markdown
# Deployment Steps

1. Pre-deployment
   - Backup database: `pg_dump techstore > backup.sql`
   - Create new RDS instance (staging)

2. Code Deployment
   - Git pull from main branch
   - Docker build + push to registry
   - Blue-green deployment

3. Post-deployment
   - Run smoke tests
   - Monitor logs (5 min)
```

### Administrator Manual

```markdown
# TechStore Administrator Guide

## Product Management
1. Login as admin
2. Navigate to "Products"
3. Click "Add Product"
4. Fill: Name, Price, Description, Image
5. Click "Save"

## Order Management
1. View all orders
2. Update status: Processing → Shipped → Delivered
3. Send email notification
```

---

## INTEGRATION ARTIFACTS

### ЛЗ 3 Artifact → ЛЗ 8

**budget-detailed.csv аудандау (Расталған):**

```
Апта 1: Еңбек 290K + Инфра 85K + Лицензия 30K + Резерв 927K = 1,332K ₸
Апта 12: Еңбек 195K + Инфра 170K + Лицензия 50K + Резерв 309K = 724K ₸
─────────────────────────────────────────────────────────────
Еңбек (12 ай): 3,095,000 ₸
Инфра (12 ай): 1,955,000 ₸
Лицензиялар (12 ай): 590,000 ₸
Тәуекел резерв (ЛЗ 7): 5,563,250 ₸
ЖАЛПЫ: 11,203,250 ₸
```

### ЛЗ 5 Artifact → ЛЗ 8

**release-plan.md** читын:

```
R0 Infrastructure (Week 1–2)
├─ Docker Compose дайын (Apта 1) ✓
├─ CI/CD pipeline дайын (Apта 2) ✓
└─ Monitoring орната (Apта 2) ✓

R1 MVP (Week 1–8)
├─ Auth (TS-01–02): Apта 2 ✓
├─ Catalog (TS-03–04): Apта 4 ✓
├─ Cart (TS-05–06): Apта 6 ✓
└─ Orders (TS-07–08): Apта 8 ⏳
```

### ЛЗ 7 Artifact → ЛЗ 8

**raid-log.md** читын:

```
R02 Өндіру қырсығы (60% × Ж = 0.60)
├─ Mitigation: FastAPI training (8h)
├─ Timeline: Апта 1
├─ Owner: Әзіршіл
└─ Status: ✓ Complete

R20 Деректер ақындау (60% × Ж = 0.60)
├─ Mitigation: Gitleaks + .gitignore
├─ Timeline: Апта 1
├─ Owner: DevOps
└─ Status: ✓ Complete
```

---

## ТИЕТПІ ТҮЗЕТУ (Appendix)

### A. Өндіргін Технологиялар

```
Backend:
  - Python 3.11
  - FastAPI 0.104
  - PostgreSQL 15
  - SQLAlchemy ORM

Frontend:
  - React 18
  - Tailwind CSS 3.3
  - Axios (API client)

DevOps:
  - Docker + Docker Compose
  - GitHub Actions (CI/CD)
  - Prometheus + Grafana (monitoring)
  - Jest + Locust (testing)
```

### B. SLA/SLO Өндіктерінің Нәтиненің

```
Өндіргін,SLO,Error Budget
Catalog Load,99.0%,7.2 hours/month
Auth Speed,99.5%,3.6 hours/month
Cart Add,99.0%,7.2 hours/month
Orders,98.0%,14.4 hours/month
Composite,98.5%,10.8 hours/month
```

### C. Контактты Ақпарат

| Роль | Адамы | Email | Телефон |
|------|-------|-------|---------|
| Sponsor | Оқытушысы | instructor@uni.edu | +7 (XXX) XXX-XX-XX |
| PO | Өндіргін | po@techstore.local | +7 (XXX) XXX-XX-XX |
| Developer | Әзіршіл | dev@techstore.local | +7 (XXX) XXX-XX-XX |
| DevOps | DevOps сой | devops@techstore.local | +7 (XXX) XXX-XX-XX |

---

## ҚАБЫ ҚҰЗІҢІЗ

Осы README-де ЛЗ 8 операциялық жоспарлау интеграциялы болады:

✓ **SoW** — Жұмыс құлынсыздығы толық белгілі  
✓ **SLA/SLO/SLI** — Операциялық талаптар 99.0–99.99% ғана  
✓ **Hosting** — VPS таңдау (170K/ай, 99.99% uptime)  
✓ **Budget** — 11,203,250 ₸ (Еңбек 3.1M + Инфра 1.96M + Лицензия 590K + Резерв 5.56M), ROI 137%, Payback 18 ай  
✓ **Oryntan** — Docker Compose, Python venv, npm install  
✓ **Monitoring** — Prometheus, Grafana, CI/CD pipeline  
✓ **Mitigation** — ЛЗ 7 Top 5 Risks алдын ала  

---

**Құжат нұсқасы:** 1.0  
**Өндіргін статусы:** 100% (ЛЗ 1–8 аяқталды)  
**Мерзім статусы:** On schedule (14 / 15 апта)  
**Соңғы жаңарту:** 2 желтоқсан 2026

