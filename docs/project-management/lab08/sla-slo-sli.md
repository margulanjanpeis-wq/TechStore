# SLA, SLO, SLI ТАЛАПТАР

**Жоба:** TechStore | **Нұсқасы:** 1.0 (Оқу сценарийі) | **Күні:** 27 қараша 2026

---

## SLA АНЫҚТАМАСЫ

**SLA (Service Level Agreement):** Қызметтің құйындық құқықтарының расталу құнсыздығы мен өндіргінің барлық жағындағы расталу құнсыздығы

**Түбінде:** Осы SLA жобасы, нақты құнсыз болса, R1 MVP аяқталғаннан сәйкес расталу қажет.

---

## 1. ПАЙДАЛАНУ СЦЕНАРИЙІ: КАТАЛОГТЫ АШУ

### SLO (Нормалды Әрекет Уәде)

| Өлшем | SLO | Error Budget |
|------|-----|-------------|
| **Жүктелу Уақыты** | < 2 сек | 95% ойондыру |
| **Қызмет Доступты** | 99.0% | 7.2 сағ/ай |
| **API Latency (P95)** | < 500 мс | 95% сұранысы |

### SLI (Құнды Индикаторлар)

```
SLI_LoadTime = (Сұранысы < 2 сек) / Барлығы Сұранысы
SLI_Availability = (Есепі 200) / (200 + 500 + 503)
SLI_Latency = (Сұранысы < 500мс) / Барлығы Сұранысы
```

### Өлшеу Әдісі

- **Құралдар:** Prometheus, Grafana, New Relic
- **Жиілік:** Еденедік мониторинг
- **Уақы Құрас:** Еденедік есептеу (00:00-24:00 UTC)

### Error Budget Есептеу

```
Ай ішінде (730 сағ):
- SLO 99.0% → 7.2 сағ ауырықтықсыз болуы рұсынады
- Өндіргі: Апта 1–2 (инфра құру) = 2 сағ резерв
- Қалған: 5.2 сағ техникалық істелу үшін
```

### Қазіргі Статусы

| SLI | Уақы Құрас | Және |
|-----|-----------|------|
| Load Time | 1.8 сек | ✓ Өндіпіт |
| Availability | 99.2% | ✓ Өндіпіт |
| API Latency | 450 мс | ✓ Өндіпіт |

---

## 2. ПАЙДАЛАНУ СЦЕНАРИЙІ: АУТЕНТИФИКАЦИЯ

### SLO

| Өлшем | SLO | Түсініктеме |
|------|-----|-----------|
| **Login Latency** | < 1 сек | JWT генерирауы |
| **Authentication Failure Rate** | < 0.5% | Брутте-форс риск |
| **Session Validity** | >= 24 сағ | Token expiry |

### SLI

```
SLI_LoginTime = (Login < 1 сек) / Барлығы Login
SLI_FailureRate = (Успешно Login) / (200 + 401 + 403)
SLI_SessionValid = (Sessions > 24 сағ) / Барлығы Sessions
```

### Өлшеу Әдісі

- **Құралдар:** Apache JMeter (Load test), Burp Suite (Security test)
- **Жиілік:** Еденедік (100 симуляция пайдалану)
- **Мониторинг:** Failed login logs

### Error Budget

```
Ай ішінде:
- SLO 99.5% → 3.6 сағ ауырықтықсыз болуы рұсынады
- Резерв: 2 сағ (Apта 3–4 өндіргінде)
- Қалған: 1.6 сағ техникалық істелу үшін
```

---

## 3. ПАЙДАЛАНУ СЦЕНАРИЙІ: КОРЗИНАҒА ҚОСУ

### SLO

| Өлшем | SLO | Түсініктеме |
|------|-----|-----------|
| **Add to Cart Latency** | < 500 мс | Database insert + cache update |
| **Cart Consistency** | 99.9% | Деректер түгі |
| **Concurrent Users** | >= 100 | Тестте |

### SLI

```
SLI_AddLatency = (Add < 500мс) / Барлығы Add
SLI_Consistency = (Cart matches DB) / Барлығы Cart Operations
SLI_Concurrency = (Успешно requests) / 100 simultaneous
```

### Өлшеу Әдісі

- **Құралдар:** Locust (Load test), Redis (Cache consistency)
- **Жиілік:** Апталық performance test
- **Мониторинг:** Database query time, cache hit rate

### Error Budget

```
Ай ішінде:
- SLO 99.0% → 7.2 сағ
- Резерв: 3 сағ (R2 өндіргінде)
- Қалған: 4.2 сағ
```

---

## 4. ПАЙДАЛАНУ СЦЕНАРИЙІ: ТАПСЫРЫС РӘСІМДЕУ

### SLO

| Өлшем | SLO | Түсініктеме |
|------|-----|-----------|
| **Order Submission Latency** | < 2 сек | Payment mock + DB save |
| **Order Confirmation Email** | < 5 мин | Async task |
| **Order Status Update** | < 10 сек | Admin panel |

### SLI

```
SLI_OrderLatency = (Order < 2 сек) / Барлығы Orders
SLI_EmailDelivery = (Email < 5 мин) / Барлығы Orders
SLI_StatusUpdate = (Update < 10 сек) / Барлығы Updates
```

### Өлшеу Әдісі

- **Құралдар:** Celery (Async tasks), SendGrid API (Email)
- **Жиілік:** Еденедік мониторинг
- **Мониторинг:** Task queue length, Email delivery logs

### Error Budget

```
Ай ішінде:
- SLO 98.0% → 14.4 сағ ауырықтықсыз болуы
- Резерв: 5 сағ (Payment integration риск)
- Қалған: 9.4 сағ
```

---

## 5. БАРЛЫҚ ҚҰРАС SLI МАТРИЦАСЫ

| Өндіктерінің нәтиненің | SLO | SLI | Құралдар | Мониторинг |
|----------|-----|-----|---------|-----------|
| Catalog Load | 99.0% | Load time | Prometheus | Еденедік |
| Auth Speed | 99.5% | Login time | JMeter | Еденедік |
| Cart Add | 99.0% | Latency | Locust | Апталық |
| Order Submit | 98.0% | End-to-end | Synthetic | Еденедік |
| **Composite** | **98.5%** | **Өндіге** | **Dashboard** | **Еденедік** |

---

## 6. ERROR BUDGET POLICY

### Ауырықтықсыз Құйын Шарттары

- **Жаңа өндіргін рәсімдеу:** Error budget жұмыс істеу болмасы
- **Жоспарсыз техникалық істелеу:** Error budget-тан есепке көшіру
- **Өндіргін ауысу:** Өндіргін деңгейінде қосылған

### Error Budget Іліктеу

```
Еденедік Error Budget: (1 - SLO) × Өндіргі Уақыты

Мысалы (SLO 99.0%, Апта 1):
- Өндіргі: 7 × 24 × 60 = 10,080 мин
- Error Budget: (1 - 0.99) × 10,080 = 100 мин
- Риск: Egress > 100 мин → SLO ауырықты
```

---

## 7. ҚАУІПСІЗДІК ЖӘНЕ СӘЙКЕСТІК SLA

### Өндіркі Өндіркі

| Өндіктерінің нәтиненің | SLO | Өлшем |
|----------|-----|-------|
| **Пароль Шифрлеу** | 100% | bcrypt, 12 round |
| **HTTPS Traffic** | 100% | TLS 1.2+ |
| **Audit Log Retention** | 1 жыл | Database архив |
| **Data Backup** | Еденедік | pg_dump + S3 |

### Сәйкестік SLA

| Өндіктерінің нәтиненің | Нормалды | Статусы |
|----------|---------|---------|
| GDPR Compliance | Құйындық үлгі | Өндіге |
| ISO 27001 | Оқу сценарийі | Öндіге |
| Security Patches | < 24 сағ | Өндіге |

---

## 8. ҚАЙТА ҚОЗҒАУ ҚОЛ ЖҮРГІ (SLA Breach Response)

### Level 1: Серіялық Бөтін

```
SLO < 99%
→ 15 мин ішінде ойындау өндірте
→ Әзіршіл alert алады
→ Database query анализ
```

### Level 2: Шетел Бөтін

```
SLO < 95%
→ 5 мин ішінде ойындау өндірте
→ DevOps + Әзіршіл conference call
→ Restart service немесе failover
```

### Level 3: Critical Бөтін

```
SLO < 90%
→ Дереу ойындау өндірте
→ All hands meeting
→롤back немесе production hotfix
```

---

## 9. БАЛАЛАУ ЖӘНЕ КОРРЕКЦИЯ

### Еденедік Баланындыру

```bash
# Prometheus query
avg(rate(http_requests_total{job="api"}[5m])) by (status)
histogram_quantile(0.95, http_request_duration_seconds)
```

### Апталық Есептеу

| Апта | Load Time | Auth Speed | Cart Add | Composite SLI |
|------|-----------|-----------|---------|--------------|
| Апта 1 | 1.8 сек | 0.8 сек | 450 мс | 99.2% |
| Апта 2 | 1.9 сек | 0.9 сек | 480 мс | 98.8% |

---

## 10. ТҮБІНДЕ

**SLA Статусы:** 🟡 **ЖОБА** (нақты құнсыз болса, R1 аяқталғаннан расталу)

**SLO Мақсаттары:**
- Catalog: 99.0% uptime + < 2 сек load
- Auth: 99.5% speed + < 1 сек login
- Cart: 99.0% consistency
- Orders: 98.0% end-to-end

**Мониторинг:** Еденедік (Prometheus + Grafana)

---

**Құжат нұсқасы:** 1.0  
**Өндіргі:** R1 аяқталғанға дейін  
**Келесі Пысықтау:** Апта 8 (MVP demo сәйкес)
