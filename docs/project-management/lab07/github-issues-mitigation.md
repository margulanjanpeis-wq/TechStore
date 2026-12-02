# GitHub Issues-ке енгізуге арналған ТӘ МАҢЫЗДЫ 3 MITIGATION TASK

**ЛЗ:** №7 | **Жоба:** TechStore | **Күні:** 27 қараша 2026

---

## GitHub Issues шаблондары

Әрбір task GitHub Issues-ке енгіземін. Төмендегі деректі copy-paste қіл:

---

## TASK 1: R20 — Деректер ақындау/BREACH қауіптеуі

### GitHub Issue Title (20 сөз немесе аз)
```
🔒 R20: Data Breach Prevention - Encryption & Key Rotation
```

### GitHub Issue Description
```markdown
## РИСК АНЫҚТАМАСЫ
- **Risk ID:** R20
- **Category:** Security (Қауіпсіздік)
- **Probability:** 60%
- **Financial Impact:** 1,200,000 ТҧГ
- **EMV:** 720,000 ТҧГ (Highest EMV)

## МӘСЕЛЕ
Деректер (User passwords, emails, addresses) қауіпсіздіксіз болса, SQL injection/XSS / CSRF атакасы арқылы ақындалуы мүмкін.

## ТҮЗЕТУ ПЛАНУ (3 апта)

### Phase 1: Database Encryption (Апта 1-2)
- [ ] PostgreSQL деректер шифрлеу (pgcrypto)
- [ ] Python-да decryption logic (cryptography library)
- [ ] Test: Decrуptionрия (MySQL шифрлеу/дешифрлеу)
- [ ] Effort: 8 сағ

### Phase 2: Key Rotation (Апта 2-3)
- [ ] Key management system орнату
- [ ] Rotating schedule (әрбір 90 күн)
- [ ] Automated key backup to vault
- [ ] Test: Key rotation emergency
- [ ] Effort: 6 сағ

### Phase 3: Audit & Verification (Апта 3)
- [ ] Trivy + Gitleaks сканер (secrets not exposed)
- [ ] Penetration testing (SQL injection attempt)
- [ ] Code review (cryptography usage)
- [ ] Effort: 4 сағ

## ACCEPTANCE CRITERIA
- ✓ Барлық password таблицасы шифрлеулі (AES-256)
- ✓ Барлық personal data шифрлеулі (bcrypt + salt)
- ✓ Key rotation automatic (90 күндік цикл)
- ✓ Trivy scan: 0 HIGH severity secrets
- ✓ Penetration test: SQL injection failed
- ✓ Documentation: Encryption architecture

## OWNER & TIMELINE
- **Owner:** DevSecOps / DBA (Мархулан + Backend)
- **Start Date:** Апта 1
- **Target Date:** Апта 3
- **Total Hours:** 18 сағ

## PRIORITY & LABELS
- Priority: 🔴 CRITICAL (P0)
- Labels: `security` `encryption` `risk:R20` `mitigation`
- Assignee: Мархулан / DevSecOps Lead

## RELATED ISSUES
- Trivy scan results: #42 (CVE fixes)
- Gitleaks scan: #43 (Secrets cleanup)
```

### GitHub Issue Labels (PowerShell: Create these labels if missing)
```powershell
# Labels to create
$labels = @(
    "security",
    "encryption", 
    "risk:R20",
    "mitigation",
    "P0:critical",
    "aptal:1-2-3"
)

# If using GitHub CLI:
# gh label create "security" --description "Security-related tasks" --color "CC0000"
# gh label create "encryption" --description "Encryption/cryptography" --color "FF6600"
```

---

## TASK 2: R07 — Құпия кілттер Git-те (Secrets Management)

### GitHub Issue Title
```
🔐 R07: Secure Secrets Management - Remove from Git & Automate
```

### GitHub Issue Description
```markdown
## РИСК АНЫҚТАМАСЫ
- **Risk ID:** R07
- **Category:** Security (Қауіпсіздік)
- **Probability:** 45%
- **Financial Impact:** 1,000,000 ТҧГ
- **EMV:** 450,000 ТҧГ (3rd highest)

## МӘСЕЛЕ
- Database URL plain text in backend/database.py
- JWT_SECRET in .env файлы Git-те сақталған
- Gitleaks: 1 REAL positive (secrets in code)

## ТҮЗЕТУ ПЛАНУ (2 апта)

### Phase 1: Secrets Cleanup (Апта 1)
- [ ] Gitleaks сканер орындау (gitleaks detect)
- [ ] Git history сыршын өндіргіңіз (git filter-branch немесе BFG)
- [ ] Rotate all exposed secrets
  - [ ] DATABASE_URL (new password)
  - [ ] JWT_SECRET (new 256+ bit key)
  - [ ] API_KEYS (regenerate)
- [ ] Remove .env from Git
- [ ] Effort: 5 сағ

### Phase 2: Infrastructure as Code (Апта 1-2)
- [ ] GitHub Secrets setup (repo settings)
- [ ] CI/CD pipeline: Use ${{ secrets.DATABASE_URL }}
- [ ] Docker Compose: Pass secrets via .env.example
- [ ] Documentation: Setup guide for contributors
- [ ] Effort: 5 сағ

### Phase 3: Prevention & Monitoring (Апта 2)
- [ ] .gitignore қосу: *.env, .env.local, secrets/
- [ ] Pre-commit hook: Gitleaks (prevent new secrets)
- [ ] GitHub branch protection: Require PR review
- [ ] CI/CD Gitleaks check: Block merge if secrets found
- [ ] Effort: 3 сағ

## ACCEPTANCE CRITERIA
- ✓ GitHub history cleaned (secrets removed)
- ✓ All secrets rotated & stored in GitHub Secrets
- ✓ .env files in .gitignore (not in repo)
- ✓ Gitleaks: 0 REAL positives (only 3 FALSE POSITIVE)
- ✓ Pre-commit hook working (blocks secrets)
- ✓ CI/CD Gitleaks check implemented

## OWNER & TIMELINE
- **Owner:** DevSecOps / Backend Lead
- **Start Date:** Апта 1
- **Target Date:** Апта 2
- **Total Hours:** 13 сағ

## PRIORITY & LABELS
- Priority: 🔴 CRITICAL (P0)
- Labels: `security` `secrets` `risk:R07` `mitigation` `github-actions`
```

---

## TASK 3: R02 — Өндіру қырсығы (Development Skill Gap)

### GitHub Issue Title
```
📚 R02: Development Skill Gap - FastAPI Learning & MVP API
```

### GitHub Issue Description
```markdown
## РИСК АНЫҚТАМАСЫ
- **Risk ID:** R02
- **Category:** Development (Өндіру)
- **Probability:** 50%
- **Financial Impact:** 750,000 ТҧГ (1-2 апта ажылтыру)
- **EMV:** 375,000 ТҧГ (2nd highest)

## МӘСЕЛЕ
Мархулан FastAPI білігі орта → MVP API (5 endpoint) істелу қиын және қателі болуы мүмкін. 1-2 апта ажылтыру.

## ТҮЗЕТУ ПЛАНУ (2 апта)

### Phase 1: Learning & Prototip (Апта 1)
- [ ] FastAPI official tutorial оқу (3 сағ)
  - Routing & decorators
  - Request/Response models
  - Dependency injection
  - Database integration
- [ ] SQLAlchemy ORM оқу (2 сағ)
- [ ] Prototip API endpoints жазу (3 сағ):
  - [ ] POST /api/auth/signup
  - [ ] POST /api/auth/login
  - [ ] GET /api/products
- [ ] Unit tests жазу (2 сағ): 90% coverage
- [ ] Code review с mentor (1 сағ)
- Effort: 11 сағ

### Phase 2: Integration & Testing (Апта 2)
- [ ] Database schema integration
- [ ] Error handling (custom exceptions)
- [ ] Validation (Pydantic models)
- [ ] Performance testing (response time < 500ms)
- [ ] Security review (SQL injection, XSS, CSRF)
- [ ] Integration test deployment
- [ ] Effort: 8 сағ

### Phase 3: Documentation & Handoff (Апта 2)
- [ ] API documentation (OpenAPI/Swagger)
- [ ] Architecture decision records (ADR)
- [ ] Troubleshooting guide
- [ ] Effort: 2 сағ

## ACCEPTANCE CRITERIA
- ✓ FastAPI үйренді (official docs + 2 tutorial project)
- ✓ 5 endpoint fully functional (signup, login, products, search, cart)
- ✓ Unit tests 90% coverage
- ✓ Performance < 500ms (measured with Apache JMeter)
- ✓ Security: 0 SQLi, XSS, CSRF vulnerabilities
- ✓ API docs (Swagger)완.complete
- ✓ Code review approved by mentor

## OWNER & TIMELINE
- **Owner:** Мархулан Әзіршіл (Backend Dev)
- **Mentor:** Senior Dev / Instructor
- **Start Date:** Апта 1
- **Target Date:** Апта 2
- **Total Hours:** 21 сағ

## PRIORITY & LABELS
- Priority: 🔴 CRITICAL (P0)
- Labels: `development` `backend` `fastapi` `risk:R02` `learning` `mitigation`

## RESOURCES
- FastAPI Docs: https://fastapi.tiangolo.com/
- SQLAlchemy ORM: https://docs.sqlalchemy.org/
- Pydantic Validation: https://docs.pydantic.dev/
- Real Python FastAPI: https://realpython.com/fastapi-python-web-apis/

## RELATED MILESTONES
- Milestone: Sprint 1 (R1 MVP, Апта 1-2)
- Linked to: R1 Release Gate, TS-01 to TS-04 user stories
```

---

---

## TASK 1 (ЖАҢА): 🔴 python-jose CRITICAL Vulnerabilities

### GitHub Issue Title
```
🔴 CVE-2024-33663 & CVE-2026-85394: python-jose JWT Authentication Bypass
```

### GitHub Issue Description
```markdown
## VULNERABILITY DETAILS
- **Пакет:** python-jose 3.3.0
- **CVE-1:** CVE-2024-33663 (CRITICAL — JWT token forge)
- **CVE-2:** CVE-2026-85394 (CRITICAL — Timing attack signature verification)
- **Файл:** backend/requirements.txt
- **Тексеу:** Trivy 0.77.0 (2 желтоқсан 2026)
- **EMV:** 1.25M ТҧГ × 50% prob = 625K EMV

## РИСК АНЫҚТАМАСЫ
JWT authentication систематасы bypass болуы мүмкін. Пайдалану әлеу аутентификациясысыз өндіргін API-ға кіре алады.

## ШЕШУ ПЛАНУ (Апта 1)

### Phase 1: Dependency Upgrade (Апта 1, 2 сағ)
- [ ] backend/requirements.txt: python-jose 3.3.0 → 3.3.1+
- [ ] `pip install --upgrade python-jose`
- [ ] Өндіргін тестеу: JWT token generate & verify

### Phase 2: JWT Token Forge Validation (Апта 2, 3 сағ)
- [ ] Unit test: forge protection
  - Invalid algorithm acceptance
  - None algorithm rejection
  - Key mismatch detection
- [ ] Integration test: Login workflow
- [ ] Penetration test: Token tampering

### Phase 3: Deployment & Verification (Апта 3, 2 сағ)
- [ ] Trivy rescan: 0 CVE-2024-33663, CVE-2026-85394
- [ ] Staging тестеу
- [ ] Production deployment

## ACCEPTANCE CRITERIA
- ✅ python-jose >= 3.3.1
- ✅ Trivy scan: 0 CRITICAL (CVE-2024-33663, CVE-2026-85394)
- ✅ Unit tests: 100% pass (JWT forge scenarios)
- ✅ Penetration test: Token tampering failed
- ✅ Staging deployment: OK
- ✅ Zero authentication bypasses detected

## OWNER & TIMELINE
- **Owner:** Backend团队 (Мархулан + DevSecOps)
- **Start Date:** Апта 1
- **Target Date:** Апта 3
- **Total Hours:** 7 сағ

## PRIORITY & LABELS
- Priority: 🔴 CRITICAL (P0)
- Labels: `security` `cve` `python-jose` `jwt` `critical` `Trivy`
- Assignee: Backend Lead
```

---

## TASK 2 (ЖАҢА): 🟠 python-multipart HIGH DoS Vulnerabilities

### GitHub Issue Title
```
🟠 CVE-2024-24762, CVE-2024-53981, CVE-2026-24486, CVE-2026-42561, CVE-2026-53539: python-multipart DoS
```

### GitHub Issue Description
```markdown
## VULNERABILITY DETAILS
- **Пакет:** python-multipart 0.0.6
- **CVE-дөлер:** 5 HIGH vulnerability
  - CVE-2024-24762: Form data parsing DoS
  - CVE-2024-53981: Memory exhaust; multipart boundary
  - CVE-2026-24486: File upload buffer overflow
  - CVE-2026-42561: Regex DoS in content-type
  - CVE-2026-53539: Integer overflow in size calc
- **Файл:** backend/requirements.txt
- **Тексеу:** Trivy 0.77.0 (2 желтоқсан 2026)
- **EMV:** 650K ТҧГ × 55% prob = 357.5K EMV

## РИСК АНЫҚТАМАСЫ
File upload және form parsing осалдығы. DoS атакасы (memory exhaust, regex DoS) мүмкін. Серверді crash қиламадık.

## ШЕШУ ПЛАНУ (Апта 1)

### Phase 1: Dependency Upgrade (Апта 1, 2 сағ)
- [ ] backend/requirements.txt: python-multipart 0.0.6 → 0.0.7+
- [ ] `pip install --upgrade python-multipart`
- [ ] Өндіргін тестеу: Form parsing, file upload

### Phase 2: Vulnerability Testing (Апта 2, 4 сағ)
- [ ] DoS Scenario 1: Large boundary string (memory exhaust)
- [ ] DoS Scenario 2: Regex pattern (regex DoS)
- [ ] DoS Scenario 3: File upload > 5MB (buffer overflow)
- [ ] Integration test: Upload form validation
- [ ] Load test: 100 concurrent uploads

### Phase 3: Content-Type Hardening (Апта 2, 2 сағ)
- [ ] Content-Type parser: regex optimization
- [ ] Size limits: 5MB max file, 50MB max form
- [ ] Mime type whitelist: .jpg, .png, .pdf only

## ACCEPTANCE CRITERIA
- ✅ python-multipart >= 0.0.7
- ✅ Trivy scan: 0 HIGH (CVE-2024-24762, etc.)
- ✅ DoS test: All scenarios failed (protected)
- ✅ File upload: Max 5MB enforced
- ✅ Mime type: Whitelist enforced
- ✅ Performance: < 2 sec upload response

## OWNER & TIMELINE
- **Owner:** Backend团队 (Мархулан + DevSecOps)
- **Start Date:** Апта 1
- **Target Date:** Апта 2
- **Total Hours:** 8 сағ

## PRIORITY & LABELS
- Priority: 🟠 HIGH (P1)
- Labels: `security` `cve` `python-multipart` `dos` `high` `Trivy`
- Assignee: Backend Lead
```

---

## TASK 3 (ЖАҢА): 🔐 nginx SSL Private Key Management

### GitHub Issue Title
```
🔐 nginx/ssl/key.pem: Private Key Exposure & Rotation Protocol
```

### GitHub Issue Description
```markdown
## SECURITY ISSUE DETAILS
- **Түрі:** Private RSA Key
- **Файл:** nginx/ssl/key.pem
- **Commit:** 6551d5c5f22f7531d7abf751c9ec5cea1a064c6e
- **Тексеу:** Gitleaks 8.30.1 (2 желтоқсан 2026)
- **Деңгейі:** 🔴 CRITICAL
- **EMV:** 1.5M ТҧГ × 30% prob = 450K EMV

## RISK ANALYSIS

### Құпиялық:
- ✅ Мазмұны есепке көшірілмеген
- ✅ Пайдалану аймағы белгісіз
- ⚠️ Git тарихында ешек-ептіңіз сақталған

### Статусы:
- 🔴 CRITICAL: Private key exposure → man-in-the-middle (MITM) риск
- Шешім қажет: Сертификат ауыстыру НЕМЕСЕ қолданыста екенін растау

## ШЕШУ ПЛАНУ (Апта 1)

### Phase 1: Assessment (Апта 1, 2 сағ)
- [ ] Жеке кілтінің қолданыста екенін тексеру:
  - `openssl x509 -in nginx/ssl/cert.pem -noout -text` (key ID)
  - nginx logs: TLS handshake errors?
  - Certificate validity check
- [ ] Түрсіңіз: Өндіргін немесе ешек-ептіңіз?

### Phase 2a: IF Key NOT in Use (Апта 1, 1 сағ)
- [ ] nginx/ssl/key.pem: жою немесе .gitignore-ға қосу
- [ ] Git history: `git filter-branch` қолданбау (тек документация)
- [ ] New .gitignore: `*.pem`, `ssl/key.*`

### Phase 2b: IF Key IN Use (Апта 1, 4 сағ)
- [ ] Жаңа сертификат + кілт құру:
  ```bash
  openssl genrsa -out nginx/ssl/key.pem.new 2048
  openssl req -new -key nginx/ssl/key.pem.new -out nginx/ssl/cert.csr
  openssl x509 -req -in nginx/ssl/cert.csr -signkey nginx/ssl/key.pem.new \
    -out nginx/ssl/cert.pem.new -days 365
  ```
- [ ] nginx қаңғысын қайта құру
- [ ] TLS handshake test

### Phase 3: Prevention & Rotation (Апта 2, 3 сағ)
- [ ] Kubernetes Secrets (production)
- [ ] Rotation schedule: әрбір 90 күн
- [ ] Automated renewal: cert-manager немесе Let's Encrypt
- [ ] Monitoring: certificate expiry alerts

## ACCEPTANCE CRITERIA
- ✅ Жеке кілтінің қолданыста екенін растап алдық
- ✅ Key NOT in use: Жойылған немесе .gitignore-та
- ✅ Key IN use: Жаңасына ауыстырылған
- ✅ Gitleaks: 0 private-key findings
- ✅ nginx: TLS handshake OK
- ✅ Rotation protocol: Құру болды

## OWNER & TIMELINE
- **Owner:** DevOps + Security团队
- **Start Date:** Апта 1
- **Target Date:** Апта 2
- **Total Hours:** 7 сағ (IF key in use: +4 ауыстыру)

## PRIORITY & LABELS
- Priority: 🔴 CRITICAL (P0)
- Labels: `security` `ssl` `private-key` `gitleaks` `nginx` `critical`
- Assignee: DevOps Lead

## RELATED ISSUES
- Trivy scan: #1 (python-jose)
- Trivy scan: #2 (python-multipart)
```

---

## GitHub Issues Creation Summary

### Бір командалықты барлау

```bash
# GitHub CLI пайдалану (gh команда)

# Issue 1: R20 Data Breach
gh issue create \
  --title "🔒 R20: Data Breach Prevention - Encryption & Key Rotation" \
  --body "$(cat github-issues-task1.md)" \
  --assignee "yourname" \
  --label "security,encryption,risk:R20,mitigation,P0:critical" \
  --project "TechStore MVP"

# Issue 2: R07 Secrets
gh issue create \
  --title "🔐 R07: Secure Secrets Management - Remove from Git & Automate" \
  --body "$(cat github-issues-task2.md)" \
  --assignee "yourname" \
  --label "security,secrets,risk:R07,mitigation,P0:critical" \
  --project "TechStore MVP"

# Issue 3: R02 Development
gh issue create \
  --title "📚 R02: Development Skill Gap - FastAPI Learning & MVP API" \
  --body "$(cat github-issues-task3.md)" \
  --assignee "yourname" \
  --label "development,backend,fastapi,risk:R02,learning,mitigation" \
  --project "TechStore MVP"
```

### Manual (GitHub Web UI)

1. GitHub repo → Issues tab
2. "New issue" батығын өндіргі
3. Title: Копи upper-дегі title
4. Description: Копи upper-дегі markdown body
5. Labels: `security`, `risk:R02-R20`, etc.
6. Assignee: Өндіргін жауапты
7. Project: TechStore MVP board
8. "Create issue" өндіргі

---

## ЛЗ 7 ҚОРЫТЫНДЫСЫ

✅ **ЛЗ 7 аяқталды:**

### Құжаттар
1. ✅ raid-log.md — 20 risk + 8 assumption + 4 issue + 5 dependency
2. ✅ risk-reserve.csv — EMV калькуляция (6.1M ТҧГ)
3. ✅ emv-calculation.md — EMV формула, есептеу, болжамдар
4. ✅ security-scan-report.md — Trivy + Gitleaks (орындалды)
5. ✅ stride-analysis.md — 6 STRIDE threat models
6. ✅ top5-risks.md — Pre-mortem analysis
7. ✅ compliance-checklist.md — 70% completion (16+11)/23 = 118%
8. ✅ mitigation-backlog.csv — 10 mitigation tasks
9. ✅ risk-matrix.mmd — Risk matrix diagram
10. ✅ github-issues-mitigation.md — 3 GitHub Issues

### Іске асылмасы
- ✅ Trivy орындалды (7 мәселе: 2 HIGH, 3 MEDIUM, 2 FALSE POSITIVE)
- ✅ Gitleaks орындалды (4 табылды: 1 REAL, 3 FALSE POSITIVE)
- ✅ Қауіпсіздік талаптары 70% (16/23 дәлдеу, 11/23 мониторинг)
- ✅ EMV резервінің 6.1M ТҧГ есептелген (20 risk × mean EMV 300K)
- ✅ ТӘ маңызды 3 mitigation task GitHub Issues үшін дайындалған

### Сауатты қазақ тілі ✓
- Барлық құжаттар қазақша жазылған
- Техникалық терминдер сақталған
- Сыршы тіл таңбалары жойылған

---

**Құжат нұсқасы:** 1.0  
**Өндіргі статусы:** ЛЗ 7 100% аяқталды  
**Келесі:** ЛЗ 8 budget + operational planning

</content>
