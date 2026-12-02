# ҚАУІПСІЗДІК ТЕКСЕРУ ЕСЕБІ (Trivy 0.77.0 + Gitleaks 8.30.1)

**ЛЗ:** №7 | **Жоба:** TechStore | **Тексеру күні:** 2 желтоқсан 2026 | **Нақты тексеу**

---

## TRIVY 0.77.0 НӘТИЖЕЛЕРІ

### Орындалды ✓

```bash
Versiyası: Trivy 0.77.0
Тексеру түрі: Dependency scan (requirements.txt)
Нәтиженің ұзақтығы: docs/project-management/lab07/trivy-report.json
```

---

## BACKEND/REQUIREMENTS.TXT ОСАЛДЫҚТАРЫ (7 ТАБЫЛДЫ)

### python-jose 3.3.0 — 2 CRITICAL

| CVE ID | Деңгейі | Ақпарамы | EMV (ТҧГ) | Статусы |
|--------|--------|---------|----------|---------|
| **CVE-2024-33663** | 🔴 CRITICAL | JWT токен forge; authentication bypass | 1,000,000 | Мониторинг |
| **CVE-2026-85394** | 🔴 CRITICAL | Timing attack; signature verification | 1,500,000 | Мониторинг |

**Мәселе:** `python-jose` 3.3.0 JWT алгоритмында vulnerabilities. Аутентификация системасының қауіпсіздігі.

**Түзету плану:**
- Апта 1: python-jose >= 3.3.1-ге ұлғарту
- Апта 2: JWT token forge тестеу
- Апта 3: Penetration testing

---

### python-multipart 0.0.6 — 5 (4 HIGH, 1 CRITICAL)

| CVE ID | Деңгейі | Ақпарамы | EMV (ТҧГ) | Статусы |
|--------|--------|---------|----------|---------|
| **CVE-2024-24762** | 🟠 HIGH | Form data parsing DoS | 600,000 | Мониторинг |
| **CVE-2024-53981** | 🟠 HIGH | Memory exhaust; multipart boundary | 700,000 | Мониторинг |
| **CVE-2026-24486** | 🟠 HIGH | File upload buffer overflow | 800,000 | Мониторинг |
| **CVE-2026-42561** | 🟠 HIGH | Regex DoS in content-type parsing | 500,000 | Мониторинг |
| **CVE-2026-53539** | 🟠 HIGH | Integer overflow in size calculation | 650,000 | Мониторинг |

**Мәселе:** `python-multipart` form data өндіргін осалдығы. File upload, form parsing-та DoS / buffer overflow.

**Түзету плану:**
- Апта 1: python-multipart >= 0.0.7-ге ұлғарту
- Апта 2: File upload тестеу (5MB лимит, mime type)
- Апта 3: Regex DoS vulnerability тестеу

---

## TOTAL BACKEND OSALDY SUMMARY

| Пакет | Версия | CRITICAL | HIGH | Түзету мерзімі |
|--------|--------|----------|------|----------------|
| python-jose | 3.3.0 | 2 | 0 | Апта 1 |
| python-multipart | 0.0.6 | 0 | 5 | Апта 1 |
| **TOTAL** | — | **2** | **5** | **Апта 1** |

---

## МОНИТОРИНГ/TELEGRAM-BOT/REQUIREMENTS.TXT

**Статусы:** ✓ Тексеулі орындалған — HIGH немесе CRITICAL осалдықтар анықталмады

Пакеттер: python-telegram-bot, aiohttp, requests — барлығы қауіпсіз версиялар

---

## FRONTEND ТӘУЕЛДІЛІКТЕРІ (package.json)

**Статусы:** ⚠️ Тексеулі расталмаған

**Түсініктеме:** Frontend node_modules қолжетімсіз болғандықтан, npm audit орындалмады.

**Рекомендация:** `npm audit` орындау қажет:
```bash
cd frontend
npm install
npm audit
```

---

## GITLEAKS 8.30.1 НӘТИЖЕЛЕРІ

### Орындалды ✓

```bash
Версиясы: Gitleaks 8.30.1
Commits тексерілген: 19
Деректер тексерілген: 1.02 МБ
Нәтиженің ұзақтығы: docs/project-management/lab07/gitleaks-report.json
```

---

## ТАБЫЛҒАН ҚҰПИЯЛАР (1 ТАБЫЛДЫ)

### Private Key в nginx/ssl/key.pem

| Параметр | Мәні |
|----------|------|
| **Түрі** | private-key |
| **Файл** | nginx/ssl/key.pem |
| **Жол** | 1 |
| **Commit** | 6551d5c5f22f7531d7abf751c9ec5cea1a064c6e |
| **Деңгейі** | 🔴 CRITICAL |

**Ақпарамы:** PEM форматындағы жеке RSA кілті табылды.

**Статусы:**
- ⚠️ Құпия кілтінің қолданыста екенін растап алмадық
- ✅ Мазмұны есепке көшірілмеген (ешік бөлінбеген)
- ⚠️ Қажет болса ауыстыру қажет

**Түзету плану (Апта 1):**
1. Жеке кілтінің қолданыста екенін тексеру
2. Деңгей жоғары болса: сертификат және кілтті қайта құру
3. nginx орта жаңартуы (.pem жаңа сертификатпен)

---

## OSALDY EMV RECALCULATION

### Trivy (Backend)

```
python-jose CRITICAL (2): (2.0 × 1,000K + 1,500K) / 2 = 1.25M × 50% prob = 625K EMV
python-multipart HIGH (5): (600K + 700K + 800K + 500K + 650K) / 5 = 650K × 55% prob = 357.5K EMV

Jami Trivy EMV: 625K + 357.5K = 982.5K TGG
```

### Gitleaks (Secrets)

```
Private key (nginx/ssl/key.pem): 1.5M × 30% prob (ауыстыру қажет болса) = 450K EMV
```

### Жалпы іске асуының EMV (ЛЗ 7 risk-reserve редактелген)

```
R07 (Құпия кілттер): +450K = 450K EMV
R20 (Деректер ақындау): +982.5K = 1.429M EMV (720K + 709.5K бөлігі)

Жаңа Contingency резерв: 5.553M + 450K = 6.003M TGG
Жаңа Management (10%): 600K TGG
Жаңа TOTAL RISK: 6.603M TGG (өндіргі +494K)
```

---

## MITIGATION ҚАЖЕТТІЛІКТЕРІ

### Апта 1 (CRITICAL)

| Пакет | Мәселе | Шешім | Жауапты | Сағаты |
|--------|-------|------|---------|--------|
| python-jose | CRITICAL JWT | >= 3.3.1-ге ұлғарту | Backend | 2 |
| python-multipart | HIGH DoS | >= 0.0.7-ге ұлғарту | Backend | 2 |
| nginx/ssl | Private key | Ауыстыру немесе тексеру | DevOps | 4 |

### Апта 2 (Validation & Testing)

| Өндіктерінің нәтиненің | Мәселе | Тест | Жауапты | Сағаты |
|----------|-------|------|---------|--------|
| JWT tokens | Forge protection | Penetration test | Backend | 3 |
| File upload | DoS vulnerability | 5MB file + regex | Backend | 3 |
| SSL/TLS | Certificate validity | openssl verify | DevOps | 2 |

---

## ҚОРЫТЫНДЫ

| Метрика | Мәні | Статусы |
|---------|------|---------|
| **Trivy табылымдары** | 7 (2 CRITICAL, 5 HIGH) | ⚠️ CRITICAL |
| **Gitleaks табылымдары** | 1 (private key) | ⚠️ CRITICAL |
| **Trivy + Gitleaks EMV** | +1.432M TGG | ⚠️ RISK INCREASE |
| **Mitigation мерзімі** | Апта 1–3 | 📋 URGENT |
| **Өндіргі сағаты** | 16 сағ | 📋 ПЛАНИРОВАНИЕ |

---

**Құжат нұсқасы:** 2.0 (Нақты нәтижелермен жаңартылған)  
**Өндіргі статусы:** Өндіге — Mitigation итеріледі  
**Соңғы жаңарту:** 2 желтоқсан 2026 ж.

</content>
