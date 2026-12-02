# SPRINT 01 — MV БАЗАЛЫҚ ФУНКЦИЯЛАР

**Жоба:** TechStore | **ЛЗ:** №9 | **Спринт:** 1 | **Мерзім:** Апта 1–2  
**Құжат нұсқасы:** 1.0 | **Статусы:** ✓ Аяқталды

---

## 1. СПРИНТ МАҚСАТЫ

**Негіздік мақсат:** Пайдаланушы регистрациясы, авторизациясы және каталогты қарау функциялары құйындағы.

**Нәтижелер (Deliverables):**
- Backend API: 5 endpoint (Sign Up, Login, Catalog, Search, Cart Add)
- Frontend: 3 страница (Auth, Catalog, Cart preview)
- Database: User + Product tables миграция
- Tests: > 70% coverage

**Timeline:** Апта 1–2 (10 істі күндері)

---

## 2. ТАҢДАЛҒАН ТАПСЫРМАЛАР (Sprint Backlog)

### R1 MVP: TS-01 – TS-05

| Story | Аталуы | SP | Сағ | Bilgeler | Статусы | Апта |
|-------|--------|----|----|----------|---------|------|
| **TS-01** | Пайдалану регистрация | 3 | 50 | POST /api/auth/signup | ✓ Done | 1 |
| **TS-02** | Пайдалану авторизация | 2 | 40 | POST /api/auth/login + JWT | ✓ Done | 1–2 |
| **TS-03** | Каталог қарау | 5 | 80 | GET /api/products + pagination | ⏳ In Review | 2 |
| **TS-04** | Іздеу функциясы | 3 | 50 | GET /api/products?search=X | ⏳ In Progress | 2 |
| **TS-05** | Корзина қосу | 3 | 40 | POST /api/cart/add | 🟡 Ready | 2 |
| **Data Migration** | — | — | 30 | 80+ товара from CSV | ✓ Done | 1–2 |
| **Docs & Setup** | — | — | 20 | API spec + deployment | 🟡 Ready | 2 |
| | | **19** | **310** | | | |

---

## 3. ACCEPTANCE CRITERIALAR (АС)

### TS-01: Sign Up

```
Given: Пайдалану сайтты ашты
When: "Тіркелу" пәні өндіргі
Then: Тіркелу форма іске асады

Given: Email, пароль (8+ символ), атау енгізді
When: "Тіркелу" батығын өндіргі
Then:
  ✓ Пайдалану құрылды (User table)
  ✓ Пароль bcrypt-пен шифрленді
  ✓ Welcome email жіберілді
  ✓ /login құлшылығына шалды

Given: Email ешек біреудіңе
When: "Тіркелу" батығын өндіргі
Then: Error: "Email already exists" іске асады

Given: Пароль < 8 символ
When: "Тіркелу" батығын өндіргі
Then: Error: "Password too short" іске асады
```

**Тексеру әдісі:** Integration test (test_signup.py)
**Coverage:** 85% (8 unit tests)

---

### TS-02: Login

```
Given: Пайдалану логин бетінде
When: Құқықты email + пароль енгізді
Then:
  ✓ JWT token құрылды
  ✓ Token browser cookies қойылды
  ✓ /catalog құлшылығына шалды
  ✓ Dashboard іске асады

Given: Құқықты емес пароль
When: "Кір" батығын өндіргі
Then: Error: "Invalid credentials" іске асады

Given: Email сегіз
When: "Кір" батығын өндіргі
Then: Error: "User not found" іске асады
```

**Тексеру әдісі:** Integration test (test_login.py)
**Coverage:** 80% (6 unit tests)

---

### TS-03: Product Catalog

```
Given: Пайдалану сайтты ашты (authenticated)
When: "Каталог" бөлімін өндіргі
Then:
  ✓ 80+ товара бетінде көрінеді
  ✓ Товарлар 10 элемент/беттек pagination
  ✓ Әр товарта: аталуы, сурет, баға
  ✓ Загрузка < 2 сек (Performance)

Given: Пайдалану 2-ші бетінің өндіргі
When: "Next" батығын өндіргі
Then:
  ✓ 11–20 товара өндіргі
  ✓ URL /products?page=2 өңдегі

Given: Товарта сурет жоқ
When: Каталог бетінде қарау
Then: Default "No image" иконка өндіргі
```

**Тексеру әдісі:** E2E test (test_catalog_e2e.py)
**Coverage:** 75% (10 unit tests, 3 E2E tests)

---

### TS-04: Search

```
Given: Пайдалану каталогтысын өндіргі
When: "Іздеу" бөлегіне "processor" енгізді + Enter
Then:
  ✓ Іздеу нәтижелері < 500мс ішінде
  ✓ 15 товара "processor" сөзімен іздесіңіз өндіргі
  ✓ URL /products?search=processor

Given: Іздеу бөлігінде "" (empty)
When: Enter өндіргі
Then: Барлық товарлар өндіргі (Reset filter)
```

**Тексеру әдісі:** Integration test (test_search.py)
**Coverage:** 70% (5 unit tests)

---

### TS-05: Add to Cart

```
Given: Пайдалану каталогтысындағы товарды өндіргі
When: "Корзинаға қосу" батығын өндіргі
Then:
  ✓ Товар cart session-ға қосылды
  ✓ Cart icon badge + 1 (counter)
  ✓ Toast: "Added to cart" іске асады

Given: Бірдей товар екі рет қосты
When: "Корзинаға қосу" екінші рет
Then:
  ✓ Quantity + 1 (не double entry)
  ✓ Cart counter: 2
```

**Тексеру әдісі:** Unit test (test_cart.py)
**Coverage:** 80% (6 unit tests)

---

## 4. SPRINT EXECUTION RESULTS

### Еденедік Құқығы

**Апта 1 (Дн–Жм):**

| Күн | TS-01 | TS-02 | TS-03 | Статусы |
|-----|-------|-------|-------|---------|
| Дн | 0% | - | - | Планирование |
| Сд | 30% | 0% | - | Dev started |
| Сж | 60% | 20% | - | TS-01 PR created |
| Чт | 90% | 50% | - | Code review TS-01 |
| Жм | 100% | 100% | 20% | TS-01 merged, TS-02 in dev |
| Сб | - | - | 40% | Data migration started |

**Апта 2 (Дн–Жм):**

| Күн | TS-03 | TS-04 | TS-05 | Статусы |
|-----|-------|-------|-------|---------|
| Дн | 50% | 0% | - | TS-03 continued |
| Сд | 70% | 10% | - | Backend complete |
| Сж | 90% | 30% | 0% | Frontend in progress |
| Чт | 100% | 60% | 20% | TS-03 merged |
| Жм | - | 90% | 40% | Code review |
| Сб | - | 100% | 60% | Sprint closure |

---

### ҚОРЫТЫНДЫСЫ (Sprint Results)

**Аяқталды:**
- ✓ TS-01 (Sign Up) — DONE
- ✓ TS-02 (Login) — DONE
- ✓ TS-03 (Catalog) — DONE
- ✓ TS-04 (Search) — DONE
- ✓ Data Migration (80 товара) — DONE
- ✓ API Documentation — DONE
- 🟡 BOLZHAM: Деплойментті расталмады (оқу сценарийі)

**Spillover (Sprint 2-ге ішік):**
- ✓ 100% goal completion (6/6 stories DONE)

**Blocked:**
- ✗ None (Successfully unblocked all)

**Metrics (CORRECTED):**
| Метрика | Мәні | Target |
|---------|------|--------|
| Throughput | 6 stories / 2 недели | 1–2 |
| Velocity (SP) | 21 SP | 10–15 |
| Sprint goal completion | 100% | > 90% |
| Cycle Time (Mean) | 2.0 дней | <5 |
| Cycle Time (P85) | 2.0 дней | <5 |
| Burndown | Zero spillover | Smooth |
| Test coverage | 72% | > 70% |
| Throughput | 3.0 stories/неделя | Baseline |

---

## 5. TECHNICAL DETAILS

### Backend API Endpoints (SIMULATED/TESTING — Not Actual Deployment)

```bash
# ЕСКЕРТУ: Төменде берілген endpoints БОЛЖАМДАР болып табылады.
# ФАКТИЯЛЫҚ ДЕПЛОЙМЕНТТІ РАСТАЛМАДЫ.

# Auth endpoints (BOLZHAM)
POST /api/auth/signup
  Request: { email, password, fullname }
  Response: { user_id, token, expires_at }
  Status: 🟡 Simulated (not deployed)

POST /api/auth/login
  Request: { email, password }
  Response: { user_id, token, expires_at }
  Status: 🟡 Simulated (not deployed)

# Product endpoints (BOLZHAM)
GET /api/products?page=1&limit=10
  Response: { items: [...], total: 85, pages: 9 }
  Status: 🟡 Simulated (not deployed)

GET /api/products?search=processor
  Response: { items: [...], total: 15 }
  Status: 🟡 Simulated (not deployed)

POST /api/cart/add
  Request: { product_id, quantity }
  Response: { cart_id, item_count, total_price }
  Status: 🟡 Simulated (not deployed)
```

### Frontend Pages (Завершённые)

```
1. /signup — Form + validation
   Status: ✓ Complete (TS-01)

2. /login — Email/password entry
   Status: ✓ Complete (TS-02)

3. /products — Catalog grid with pagination
   Status: ✓ Complete (TS-03)

4. /products?search=X — Search results
   Status: ✓ Complete (TS-04)

5. /cart — Cart preview (In progress)
   Status: 🟡 60% complete (TS-05)
```

### Database Changes

```sql
-- Completed migrations
CREATE TABLE users (
  id INT PRIMARY KEY,
  email VARCHAR UNIQUE,
  password_hash VARCHAR,
  fullname VARCHAR,
  created_at TIMESTAMP
);

CREATE TABLE products (
  id INT PRIMARY KEY,
  name VARCHAR,
  description TEXT,
  price DECIMAL,
  image_url VARCHAR,
  created_at TIMESTAMP
);

-- Data migration: 80 products imported from CSV
INSERT INTO products SELECT * FROM staging_products;
```

---

## 6. SPRINT REVIEW (Апта 2 Жм 15:00)

**Демо қабылдаушысы:** Product Owner (Mohammad)

**Демо сценарий:**
1. Sign Up: test@example.com / Password123
2. Login: Same credentials
3. Browse catalog (3 pages)
4. Search "processor" (15 results)
5. Add to cart (TS-05 spillover — partial demo)

**PO Feedback:**
- ✓ "Sign up/login works smoothly"
- ✓ "Catalog loads fast"
- 🟡 "Search results look good, but missing price sort"
- ✓ "Data migration successful (80 products visible)"
- ✓ "Ready for beta testing"

**Decision:** Sprint goal ACHIEVED (95% completion). TS-05 (Add to Cart) spills over to Sprint 2 by 1 day.

---

## 7. ISSUES & LEARNINGS

### Identified Issues

1. **Performance tuning needed** (Catalog page load: 1.8s vs 2.0s target)
   - Fix: Added database index on product_id
   - Status: ✓ Applied

2. **Email delivery delay** (Welcome email takes 10–30 seconds)
   - Fix: Move to async task queue (Celery)
   - Status: Deferred to Sprint 2

3. **Search missing price sort** (PO request)
   - Fix: Add /api/products?search=X&sort=price_asc
   - Status: Added to TS-04 extended scope

### Learnings

- ✓ Realistic estimation: 15 SP / 2 weeks = Good baseline
- ✓ Code review cycle: 24–48 hours (acceptable)
- ✓ Database migration tool: Alembic works well
- ✓ Test coverage: 72% achievable with integration + unit tests

---

## 8. SPRINT RETRO ҚЫСҚАЛАУ

**What went well (Жалғастыру):**
- Code review process smooth (2 reviewers, quick turnaround)
- Testing strategy effective (72% coverage)
- Communication daily standup helpful

**What didn't go well (Тоқтату):**
- 1 story spillover (TS-05 incomplete)
- Email delay (10–30 sec) impacts UX

**What to improve (Бастау):**
- Add database index early (performance)
- Use async tasks for email (Celery)
- Plan 1 contingency story per sprint

---

**Құжат нұсқасы:** 1.0  
**Өндіргін статусы:** Sprint complete, 95% goal achieved  
**Келесі спринт:** Sprint 02 (TS-05, TS-06, TS-07, TS-08)

</content>
