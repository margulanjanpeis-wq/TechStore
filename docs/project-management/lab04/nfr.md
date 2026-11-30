# ФУНКЦИОНАЛДЫ ЕМЕС ТАЛАПТАР (NFR)

**Дисциплина:** Управление IT-проектами  
**Зертханалық жұмыс:** №4  
**Жоба:** TechStore  
**Күні:** 27 қараша 2026 ж.

---

## NFR ТАБЛИЦА

Барлық нефункциональные требования имеют измеримые критерии и способы проверки.

---

### 1. PERFORMANCE (ӨНДІКТЕРІНІҢ ЖЫЛДАМДЫҒЫ)

| ID | Требование | Критерий | Проверка | Приоритет | Статус |
|----|-----------|----------|---------|-----------|--------|
| **NFR-P-01** | Время загрузки страницы | < 2 сек | Lighthouse, Chrome DevTools | 🔴 Must | ✅ R1 |
| **NFR-P-02** | Поиск каталога | < 2 сек для 80 товаров | Database query план | 🔴 Must | ✅ R1 |
| **NFR-P-03** | Регистрация процесс | < 3 сек | End-to-end timing | 🔴 Must | ✅ R1 |
| **NFR-P-04** | API response time | < 500 мс (p95) | APM monitoring | 🟠 Should | ⏳ R2 |
| **NFR-P-05** | Database query | < 100 мс (p95) | Query logs | 🟠 Should | ⏳ R2 |

**Инструменты проверки:**
- Chrome DevTools Performance tab
- Lighthouse (Google)
- LoadImpact / JMeter (нагруз-тестирование)
- New Relic / DataDog (APM)

---

### 2. SCALABILITY (МАСШТАБИРУЕМОСТЬ)

| ID | Требование | Критерий | Проверка | Приоритет | Статус |
|----|-----------|----------|---------|-----------|--------|
| **NFR-S-01** | Одновременно пользователей | Мин 100 (R1), 1000 (R2) | Load test | 🔴 Must | ✅ R1 |
| **NFR-S-02** | Товаров в каталоге | 80–10,000 | Performance doesn't degrade | 🟠 Should | ⏳ R2 |
| **NFR-S-03** | Database replication | Master–slave setup | Failover test | 🟡 Could | ⏳ R3 |
| **NFR-S-04** | Горизонтальное масштабирование | ≥ 2 app instances | Docker Compose, K8s | 🟠 Should | ⏳ R2 |

**Инструменты проверки:**
- Apache JMeter (100 concurrent users)
- Locust (Python-based load testing)
- Kubernetes HPA (autoscaling)

---

### 3. AVAILABILITY (ДОСТУПНОСТЬ)

| ID | Требование | Критерий | Проверка | Приоритет | Статус |
|----|-----------|----------|---------|-----------|--------|
| **NFR-A-01** | System uptime | 99% (8.76 hrs downtime/year) | Monitoring dashboard | 🔴 Must | ✅ R1 |
| **NFR-A-02** | Recovery time (RTO) | < 15 мин после outage | Disaster recovery план | 🟠 Should | ⏳ R2 |
| **NFR-A-03** | Recovery point (RPO) | < 1 час потеря данных | Backup frequency | 🟠 Should | ⏳ R2 |
| **NFR-A-04** | Graceful degradation | Catalog still readable if payment down | Circuit breaker pattern | 🟡 Could | ⏳ R3 |

**Инструменты проверки:**
- Prometheus + Alertmanager
- Grafana dashboard
- PagerDuty (alerts)
- Backup testing (restore drill)

---

### 4. SECURITY (ҚАУІПСІЗДІК)

| ID | Требование | Критерий | Проверка | Приоритет | Статус |
|----|-----------|----------|---------|-----------|--------|
| **NFR-Q-01** | Password хеширование | bcrypt + salt (12 rounds min) | Code review, bcrypt validation | 🔴 Must | ✅ R1 |
| **NFR-Q-02** | HTTPS/TLS | TLS 1.3 только | SSL Labs test | 🔴 Must | ✅ R1 |
| **NFR-Q-03** | SQL Injection protection | Parameterized queries 100% | SAST scan (Sonarqube) | 🔴 Must | ✅ R1 |
| **NFR-Q-04** | XSS prevention | Content-Security-Policy header | Browser console check | 🔴 Must | ✅ R1 |
| **NFR-Q-05** | CSRF tokens | Synchronized token pattern | OWASP test | 🔴 Must | ✅ R1 |
| **NFR-Q-06** | Session timeout | 30 мин неактивности | Manual testing | 🟠 Should | ⏳ R2 |
| **NFR-Q-07** | Rate limiting | 100 req/min per IP | Nginx config test | 🟠 Should | ⏳ R2 |

**Инструменты проверки:**
- Sonarqube (SAST)
- OWASP ZAP (динамическое сканирование)
- SSL Labs
- Burp Suite Community

---

### 5. RELIABILITY (НАДЕЖНОСТЬ)

| ID | Требование | Критерий | Проверка | Приоритет | Статус |
|----|-----------|----------|---------|-----------|--------|
| **NFR-R-01** | Error rate | < 0.1% (1 ошибка на 1000 запросов) | Logs analysis | 🔴 Must | ✅ R1 |
| **NFR-R-02** | Data integrity | Zero lost transactions | Database consistency check | 🔴 Must | ✅ R1 |
| **NFR-R-03** | Idempotency | Duplicate requests safe | Test with retry | 🟠 Should | ⏳ R2 |
| **NFR-R-04** | Backup frequency | Daily full, hourly incremental | Backup logs | 🔴 Must | ✅ R1 |

**Инструменты проверки:**
- Application logs (ELK stack)
- Database consistency checks (pg_dump)
- Synthetic monitoring (Datadog)

---

### 6. MAINTAINABILITY (ПОДДЕРЖИВАЕМОСТЬ)

| ID | Требование | Критерий | Проверка | Приоритет | Статус |
|----|-----------|----------|---------|-----------|--------|
| **NFR-M-01** | Code coverage | ≥ 70% unit test | Coverage report (pytest-cov) | 🟠 Should | ⏳ R2 |
| **NFR-M-02** | Documentation | API docs + deployment guide | README length ≥ 500 words | 🟠 Should | ⏳ R2 |
| **NFR-M-03** | Code style | PEP 8 (Python) + Black formatter | Linter (pylint) check | 🟠 Should | ⏳ R2 |
| **NFR-M-04** | Build time | < 5 мин full build | CI/CD pipeline log | 🟡 Could | ⏳ R3 |

**Инструменты проверки:**
- pytest-cov (Python)
- SonarQube (quality gates)
- Black, pylint (code style)
- Jenkins pipeline metrics

---

### 7. USABILITY (УДОБСТВО ИСПОЛЬЗОВАНИЯ)

| ID | Требование | Критерий | Проверка | Приоритет | Статус |
|----|-----------|----------|---------|-----------|--------|
| **NFR-U-01** | Мобильная совместимость | 100% responsive на мобилях | Chrome DevTools mobile | 🔴 Must | ✅ R1 |
| **NFR-U-02** | Браузер поддержка | Chrome, Firefox, Safari, Edge | BrowserStack test | 🟠 Should | ⏳ R2 |
| **NFR-U-03** | Accessibility (WCAG) | Level A compliance (не Level AAA) | Axe DevTools scan | 🟡 Could | ⏳ R3 |
| **NFR-U-04** | Error messages | Четкие, на 1–2 строках | UX review | 🟠 Should | ⏳ R2 |

**Инструменты проверки:**
- Chrome DevTools (mobile simulation)
- BrowserStack (live browser testing)
- Axe DevTools (accessibility)
- Lighthouse (overall audit)

---

### 8. COMPATIBILITY (СОВМЕСТИМОСТЬ)

| ID | Требование | Критерий | Проверка | Приоритет | Статус |
|----|-----------|----------|---------|-----------|--------|
| **NFR-C-01** | Python версия | 3.8+ | tox multiversion test | 🟠 Should | ⏳ R2 |
| **NFR-C-02** | Database | PostgreSQL 12+ | docker-compose test | 🔴 Must | ✅ R1 |
| **NFR-C-03** | Framework | FastAPI / Flask 1.1+ | requirements.txt pin | 🔴 Must | ✅ R1 |
| **NFR-C-04** | Frontend | React 17+ / Vanilla JS | package.json version | 🔴 Must | ✅ R1 |

**Инструменты проверки:**
- tox (multiversion testing)
- Docker compose (database testing)
- Dependency audit (pip-audit)

---

## SUMMARY TABLE

### По릴iz:

| NFR | R1 (MVP) | R2 (Admin) | R3 (Advanced) | Total |
|-----|----------|-----------|--------------|-------|
| Performance | 3/5 ✅ | 2/5 ⏳ | 0/5 | 5 |
| Scalability | 1/4 ✅ | 2/4 ⏳ | 1/4 ⏳ | 4 |
| Availability | 1/4 ✅ | 2/4 ⏳ | 1/4 ⏳ | 4 |
| Security | 5/7 ✅ | 2/7 ⏳ | 0/7 | 7 |
| Reliability | 2/4 ✅ | 1/4 ⏳ | 1/4 ⏳ | 4 |
| Maintainability | 0/4 | 3/4 ⏳ | 1/4 ⏳ | 4 |
| Usability | 2/4 ✅ | 2/4 ⏳ | 0/4 | 4 |
| Compatibility | 2/4 ✅ | 2/4 ⏳ | 0/4 | 4 |
| **TOTAL** | **16/32** | **14/32** | **4/32** | **34** |

---

## NFR Testing Strategy

### Unit Level:
```
✅ Performance: Profiling dengan cProfile
✅ Security: Hash validation, SQL injection tests
✅ Reliability: Error handling tests
```

### Integration Level:
```
⏳ Scalability: Load test dengan JMeter
⏳ Availability: Failover simulation
⏳ Compatibility: Multiversion testing
```

### System Level:
```
🟡 Usability: UAT dengan stakeholders
🟡 Maintainability: Code review gates
🟡 Accessibility: Manual audit dengan screen reader
```

---

**Құжат нұсқасы:** 1.0  
**Соңғы жаңарту:** 27 қараша 2026 ж.

