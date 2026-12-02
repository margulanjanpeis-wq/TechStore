# STRIDE ҚАУІП МОДЕЛІ (TechStore аутентификация компоненті)

**ЛЗ:** №7 | **Компонент:** Backend Authentication (FastAPI) | **Күні:** 27 қараша 2026

---

## STRIDE АНЫҚТАМАСЫ

**STRIDE** = Spoofing + Tampering + Repudiation + Information Disclosure + Denial of Service + Elevation of Privilege

---

## 1️⃣ SPOOFING (Жалған түрі туралы)

### Қауіпі
Пайдалану жүйесін өңөй пайдалану деп сыршы болуы

### Өндіктерінің нәтиненің
- **S01:** Пароль қатынау сыршы болуы
- **S02:** JWT токен құрағана
- **S03:** OAuth 2.0 жалған

### Қорғаныс Шаралары
- bcrypt (мин. 12 round) пароль хеширау
- JWT secret key (256+ бит)
- Token validation endpoint
- Rate limiting (5 try/мин)
- CAPTCHA (5 қателі оты)

### Тексеру Әдістері
- Unit test: bcrypt validation
- Integration test: JWT decode
- Security test: Burp Suite token replay
- Penetration test: Brute force 1000 попыток

---

## 2️⃣ TAMPERING (Өндіктерінің нәтиненің бір түрін өзгерту)

### Қауіпі
Деректер немесе токен өндіргі оқсаулық болуы

### Өндіктерінің нәтиненің
- **T01:** Database өндіргі өзгерту (SQL injection)
- **T02:** JWT токен өзгерту
- **T03:** HTTP Header өзгерту (CSRF)
- **T04:** API request өндіргі өзгерту

### Қорғаныс Шаралары
- Parameterized queries (ORM)
- JWT signature validation
- CSRF tokens (double-submit)
- Request signing (HMAC)
- HTTPS TLS 1.2+

### Тексеру Әдістері
- SQL injection test: ' OR 1=1
- JWT modification test: Alter payload
- CSRF test: POST without token
- HTTPS check: SSL/TLS cert

---

## 3️⃣ REPUDIATION (Жауапсыздықтан құтылу)

### Қауіпі
Пайдалану операциясын өндіргі өндірген деп сыршылығыннан құтылуы

### Өндіктерінің нәтиненің
- **R01:** Login операция логы жоқ
- **R02:** Password change әдістері жоқ
- **R03:** Audit trail жоқ
- **R04:** Timestamp сақталмады

### Қорғаныс Шаралары
- Audit logging (всі login/logout)
- Timestamp (UTC)
- User ID + IP address
- Action description
- Database commit log

### Тексеру Әдістері
- Log analysis: Login history
- Timestamp validation
- Audit trail completeness
- Database transaction log

---

## 4️⃣ INFORMATION DISCLOSURE (Деректер ақындау)

### Қауіпі
Құпия деректер сыршы болуы

### Өндіктерінің нәтиненің
- **I01:** Пароль хеш GitHub'та
- **I02:** Database credentials env
- **I03:** API error stacktrace
- **I04:** JWT secret log файлда
- **I05:** SQL query резултаты

### Қорғаныс Шаралары
- .gitignore (secrets не болмасы)
- Gitleaks сканер
- Environment variables
- Error handling (generic messages)
- Logging без пароль/token
- Database encryption
- TLS транспорт

### Тексеру Әдістері
- Gitleaks scan
- Trivy container scan
- Code review
- Log file analysis
- Network packet analysis (Wireshark)

---

## 5️⃣ DENIAL OF SERVICE (Қызмет құралдыруы)

### Қауіпі
Өндіргін қызмет қолжетімсіз болуы

### Өндіктерінің нәтиненің
- **D01:** Brute force login (10K попыттар/сек)
- **D02:** Connection pool exhaust
- **D03:** Memory leak токен генерирау
- **D04:** CPU ысына bcrypt (13 round)
- **D05:** Database query timeout

### Қорғаныс Шаралары
- Rate limiting (5 попыткасы/мін)
- Connection pool limit (100)
- Token cache (Redis)
- bcrypt round = 12 (не 13)
- Query timeout (30 сек)
- Load balancer
- DDoS protection (Cloudflare)

### Тексеру Әдістері
- Load test: Apache JMeter (1000 users)
- Rate limit test: 10 req/sec
- Connection pool test
- Memory monitor
- Query performance test

---

## 6️⃣ ELEVATION OF PRIVILEGE (Құқықты ұлғайту)

### Қауіпі
Пайдалану вышестоящий құқықтар алуы

### Өндіктерінің нәтиненің
- **E01:** User -> Admin ауысу
- **E02:** JWT payload "role" өндіргі өзгерту
- **E03:** Admin API сыршы қызмет
- **E04:** Database role bypass
- **E05:** File upload arbitrary code

### Қорғаныс Шаралары
- Role-Based Access Control (RBAC)
- JWT validation server-side
- API authorization checks
- Database role separation
- File type validation
- Sandbox execution

### Тексеру Әдістері
- RBAC test: User can't access admin
- JWT modification test
- API authorization test
- Database role test
- File upload test (exe, php)

---

## STRIDE МАТРИЦАСЫ

| Қауіп | Компонент | Тежеу | Статусы |
|------|----------|------|--------|
| Spoofing | Login | bcrypt + JWT | Дәлдеу |
| Tampering | Database | Parameterized | Мониторинг |
| Repudiation | Audit | Logging | Дәлдеу |
| Info Disclosure | Secrets | Gitleaks | Мониторинг |
| DoS | API | Rate limit | Мониторинг |
| Elevation | RBAC | Authorization | Дәлдеу |

---

## ІСКЕ АСУЫНЫҢ ЖОСПАРЫ

**Апта 1-2:**
- .gitignore, Gitleaks орнату
- bcrypt параметрлерін дәлдеу
- JWT validation

**Апта 3-4:**
- Rate limiting іске асу
- CSRF tokens
- Audit logging

**Апта 5-6:**
- RBAC тестеу
- Penetration testing
- Security review

---

**Құжат нұсқасы:** 1.0  
**Өндіргі:** R1 (MVP) аяқталғанға дейін  
**Статусы:** Мониторинг
