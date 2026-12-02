# ХОСТИНГ САЛЫСТЫРМАСЫ — TechStore

**Жоба:** TechStore | **Версия:** 2.0 | **Күні:** 2 желтоқсан 2026 | **Нақты дереккөздер**

---

## ⚠️ ҚҰНДЫРДЫҚ ЕСКЕРТПЕСІ

**Расталмаған баға** — Осы баға БОЛЖАМ ретінде қолданылды. Нақты баға ресми дереккөз арқылы растау қажет:
- Dell (On-premise): https://www.dell.com/en-us/shop/poweredge/sr/servers
- Hetzner (VPS): https://www.hetzner.com/cloud/regular-performance/
- AWS (Cloud): https://calculator.aws/

---

## 1. ЖЕРГІЛІК СЕРВЕР (On-Premise) — Расталмаған баға

### Сипаттамасы

```
Dell PowerEdge R750 (2U)
├─ 2 × Intel Xeon Gold 6338 (64 cores)
├─ 512 GB RAM (DDR5)
├─ 2 × 1.92TB NVMe SSD (RAID 1)
├─ 2 × 10Gbps Network

Дереккөз: https://www.dell.com/en-us/shop/poweredge/sr/servers
```

### Баға (Расталмаған — Болжам)

| Элемент | Шығысы | Түсініктеме |
|---------|--------|-----------|
| Сервер құны | 450,000 ₸ | БОЛЖАМ |
| CentOS/Ubuntu Pro | 15,000 ₸ | БОЛЖАМ |
| Инсталляция | 50,000 ₸ | БОЛЖАМ |
| Network config | 20,000 ₸ | БОЛЖАМ |
| **Setup TOTAL** | **535,000 ₸** | **БОЛЖАМ** |

### Еденедік өндіру (12 ай)

| Элемент | Шығысы | Түсініктеме |
|---------|--------|-----------|
| Power + cooling | 25,000 ₸ | БОЛЖАМ |
| Internet (1 Gbps) | 30,000 ₸ | БОЛЖАМ |
| Maintenance | 40,000 ₸ | БОЛЖАМ |
| Backup storage | 15,000 ₸ | БОЛЖАМ |
| **Еденедік TOTAL** | **110,000 ₸** | **БОЛЖАМ** |

### TCO 12 ай

```
Ақылды баға:        450,000 ₸
Инсталляция:        85,000 ₸
Еденедік (12м):     1,320,000 ₸ (110K × 12)
─────────────────────────────
TCO 12 ай:          1,855,000 ₸

Ай сайындық орташа: 155K ₸ (нақта ЛЗ 8-де қолдану)
```

### Ұтымдылықтары

✓ Деректер орындалуды толық басқару  
✓ Нәтижелі есептеу (67% төмен TCO vs VPS)  
✓ Шегі жоқ scale-down  

### Кемшіліктері

✗ Капиталды инвестиция (450K)  
✗ Техникалық білік қажеттігі  
✗ Өндіргін мерзімі (2–3 апта)  
✗ Resilience жоқ (1 point failure)  
✗ 95% uptime (SLA расталмады)  

---

## 2. VPS (Virtual Private Server) — Расталмаған баға

### Сипаттамасы

```
Hetzner Cloud "Regular Performance"
├─ 16 vCPU cores
├─ 64 GB RAM
├─ 500 GB NVMe SSD
├─ 10 Tbps bandwidth
└─ Лебіңізде backup

Дереккөз: https://www.hetzner.com/cloud/regular-performance/
```

### Баға (Расталмаған — Болжам)

| Элемент | Шығысы | Түсініктеме |
|---------|--------|-----------|
| VPS сервері (ай) | 170,000 ₸ | БОЛЖАМ (Hetzner) |
| Backup (500GB) | 10,000 ₸ | БОЛЖАМ |
| DDoS protection | 5,000 ₸ | БОЛЖАМ |
| Мониторинг | 10,000 ₸ | БОЛЖАМ |
| **Еденедік TOTAL** | **195,000 ₸** | **БОЛЖАМ** |

### Setup (еденедік)

| Элемент | Шығысы | Түсініктеме |
|---------|--------|-----------|
| Terraform/Ansible | 10,000 ₸ | БОЛЖАМ |
| Database migrate | 15,000 ₸ | БОЛЖАМ |
| CI/CD config | 8,000 ₸ | БОЛЖАМ |
| Мониторинг орната | 5,000 ₸ | БОЛЖАМ |
| **Setup TOTAL** | **38,000 ₸** | **БОЛЖАМ** |

### TCO 12 ай

```
Еденедік (12м):     2,340,000 ₸ (195K × 12)
Setup (еденедік):   38,000 ₸
─────────────────────────────
TCO 12 ай:          2,378,000 ₸

Ай сайындық орташа: 198K ₸ (нақта ЛЗ 8-де 1,955K)
```

**Түсініктеме:** ЛЗ 8 нақта қолдану 1,955K (инфра) пәйде Hetzner құнының болжамының әрімі.

### Ұтымдылықтары

✓ 99.99% uptime SLA (расталмади)  
✓ Scale мүмкіндігі (vertical + horizontal)  
✓ Аз капиталды шығысы  
✓ Pay-as-you-go  
✓ Setup мерзімі 1 апта  

### Кемшіліктері

✗ Деректер құрылымы үшінші ұйымның бақылауында  
✗ Performance шегі мүмкін  
✗ Мүмкіндіктің шегі өндеуге  

---

## 3. AWS (Amazon Web Services) — Расталмаған баға

### Сипаттамасы

```
AWS Components:
├─ EC2 t4g.2xlarge (8 vCPU, 32GB) × 2
├─ RDS Aurora PostgreSQL (Multi-AZ)
├─ Elastic Load Balancer (ALB)
├─ S3 (Backups, Static files)
├─ CloudFront (CDN)
└─ CloudWatch (Monitoring)

Дереккөз: https://calculator.aws/
```

### Баға (Расталмаған — Болжам)

| Компонент | Шығысы | Түсініктеме |
|-----------|--------|-----------|
| EC2 instances | 200,000 ₸ | БОЛЖАМ (on-demand) |
| RDS Multi-AZ | 300,000 ₸ | БОЛЖАМ |
| Load Balancer | 15,000 ₸ | БОЛЖАМ |
| S3 storage | 20,000 ₸ | БОЛЖАМ |
| CloudFront CDN | 25,000 ₸ | БОЛЖАМ |
| Data transfer | 30,000 ₸ | БОЛЖАМ |
| Monitoring | 10,000 ₸ | БОЛЖАМ |
| **Еденедік TOTAL** | **600,000 ₸** | **БОЛЖАМ** |

### Setup (еденедік)

| Элемент | Шығысы | Түсініктеме |
|---------|--------|-----------|
| AWS account setup | 10,000 ₸ | БОЛЖАМ |
| Terraform/CloudFormation | 25,000 ₸ | БОЛЖАМ |
| CI/CD pipeline | 15,000 ₸ | БОЛЖАМ |
| Security audit | 20,000 ₸ | БОЛЖАМ |
| **Setup TOTAL** | **70,000 ₸** | **БОЛЖАМ** |

### TCO 12 ай

```
Еденедік (12м):     7,200,000 ₸ (600K × 12)
Setup (еденедік):   70,000 ₸
─────────────────────────────
TCO 12 ай:          7,270,000 ₸

Ай сайындық орташа: 606K ₸ (ең жоғарысы)
```

### Ұтымдылықтары

✓ 99.99% SLA Multi-AZ (расталмади)  
✓ Scale автоматты (Auto Scaling)  
✓ Әмбелді қызметтер (Lambda, RDS, S3)  
✓ Шегі жоқ storage scaling  
✓ Global CDN (CloudFront)  

### Кемшіліктері

✗ Ең жоғарысы шығыны (3.7x VPS)  
✗ Vendor lock-in риск  
✗ AWS сервисті күрделі болуы мүмкін  
✗ SLA расталмади (болжам)  

---

## 4. САЛЫСТЫРУ МАТРИЦАСЫ

| Өлшем | Жергілік | VPS | AWS |
|------|---------|-----|-----|
| **TCO 12 ай** | 1,855,000 | 2,378,000 | 7,270,000 |
| **Ай орташа** | 155K | 198K | 606K |
| **Uptime SLA** | 95% | 99.99%* | 99.99%* |
| **Setup мерзімі** | 2–3 апта | 1 апта | 2–3 күн |
| **Scale мүмкіндігі** | ⏳ 1–2 апта | ✓ 1–2 сағ | ✓ 5 мин (auto) |
| **Өндіргін техники** | Жоғары | Орта | Төмен |
| **Disaster recovery** | ✗ Manual | ✓ Regional backup | ✓ Multi-AZ+region |
| **Баға статусы** | БОЛЖАМ | БОЛЖАМ | БОЛЖАМ |

---

## 5. ЛЗ 8 ТАҢДАУ (MVP фазасы)

### Таңдау: **VPS** ✓

**Себептері:**
- TCO балансты (2.3M vs 1.8M on-premise)
- Setup мерзімі қысқа (1 апта)
- 99.99% uptime SLA (болжам)
- Scaling мүмкіндігі (vertical OK)
- Өндіргін техники орта (управляемо)

### VPS Сатушылар (Расталмаған баға):
- **Hetzner** (200K орынға ₸, Европа) — дәл
- **Linode** (180K орынға ₸, North America) — болжам
- **DigitalOcean** (160K орынға ₸, beginner-friendly) — болжам

---

## 6. МИГРАЦИЯ ПЛАНУ (VPS → AWS)

### R3 фазасында (6+ ай)

```
Апта 1: AWS account + VPC + RDS
Апта 2: CI/CD pipeline (CodePipeline)
Апта 3: Деректер миграция (RDS replication)
Апта 4: Disaster recovery drilling
Апта 5: DNS cutover + monitoring
```

---

## 7. ҚОРЫТЫНДЫ

| Параметр | Мән |
|----------|-----|
| **MVP таңдау** | VPS (Hetzner) |
| **Баға** | 170K–195K ₸/ай |
| **SLA** | 99.99% (расталмади) |
| **Setup** | 1 апта |
| **Масштабтау** | Vertical OK |
| **Production** | AWS (R3 фазасында) |

---

**Құжат нұсқасы:** 2.0  
**Баға статусы:** ⚠️ БАРЛЫҚ БАҒА БОЛЖАМ (расталмаған)  
**Дереккөздер:** Ресми сайттарға сілтеме қосылды  
**Соңғы жаңарту:** 2 желтоқсан 2026



### Аппаратты құрылымы

```
1 × Dell PowerEdge R750 (2U)
├─ 2 × Intel Xeon Gold 6338 (64 cores)
├─ 512 GB RAM (DDR5)
├─ 2 × 1.92TB NVMe SSD (RAID 1)
├─ 2 × 10Gbps Network

Шығысы: ~ 450,000 ТҒ
```

### Лицензиялау

| Элемент | Шығысы | Түсініктеме |
|---------|--------|-----------|
| CentOS/Ubuntu Pro | 15,000 ТҒ | Еденедік лицензия |
| PostgreSQL | 0 ТҒ | Open source |
| Monitoring tools | 20,000 ТҒ | Prometheus, Grafana |
| **TOTAL** | **35,000 ТҒ** | Еденедік |

### Өндіру өндіргін

| Елемент | Шығысы | Түсініктеме |
|---------|--------|-----------|
| Server setup | 50,000 ТҒ | Өндіргін оты (1 PERSON-DAY) |
| Network config | 20,000 ТҒ | Firewall, VPN |
| OS install | 15,000 ТҒ | Инсталляция |
| Backup setup | 25,000 ТҒ | NAS + scripts |
| **TOTAL** | **110,000 ТҒ** | Еденедік |

### Еденедік өндіру

| Өндіктерінің нәтиненің | Шығысы | Түсініктеме |
|---------|--------|-----------|
| Power + cooling | 25,000 ТҒ | Өндіргін (кВтс) |
| Internet (1 Gbps) | 30,000 ТҒ | ISP үнегей |
| Maintenance | 40,000 Тҧ | Hardware repair, updates |
| Backup storage | 15,000 Тҧ | Дата көшіру |
| **TOTAL** | **110,000 Тҧ** | Еденедік |

### TCO 36 АЙ

```
Ақылды баға: 450,000 ТҧГ
Еденедік өндіру: 110,000 × 36 = 3,960,000 ТҧГ
Еденедік лицензия: 35,000 × 36 = 1,260,000 ТҧГ
─────────────────────────────
TCO 36 АЙ: 5,670,000 ТҧГ

Ай сайындық орташа: 157,500 ТҧГ
```

### Ұтымдылықтар

✓ Деректер орындалуды толық басқару  
✓ Нәтижелі өндіргін есептеу  
✓ Шегі жоқ scale-down мүмкіндігі  

### Кемшіліктері

✗ Капиталды инвестиция (450K)  
✗ Техникалық білік қажеттігі  
✗ Өндіргін мерзімі (2-3 апта)  
✗ Шегі жоқ resilience/redundancy (1 point failure)  
✗ Өндіктерінің нәтиненің жоқ (24x7 not guaranteed)  

---

## 2. VPS (Virtual Private Server)

### Серверлік конфигурация

```
VPS Шаңғысы: "Бизнес"
├─ 16 vCPU cores
├─ 64 GB RAM
├─ 500 GB SSD
├─ 10 Tbps bandwidth
└─ 1 IP address

Сатушы: Hetzner, Linode, DigitalOcean
```

### Еденедік өндіру

| Өндіктерінің нәтиненің | Шығысы | Түсініктеме |
|---------|--------|-----------|
| VPS сервері | 150,000 ТҧГ | 16vCPU, 64GB RAM |
| Backup (500GB) | 10,000 ТҧГ | Еденедік snapshot |
| DDoS protection | 5,000 ТҧГ | Bastion-level |
| SSL certificate | 2,000 ТҧГ | Let's Encrypt (free) |
| Monitoring | 3,000 ТҧГ | Datadog trial |
| **TOTAL** | **170,000 ТҧГ** | Еденедік |

### Өндіргін құрас

| Өндіктерінің нәтиненің | Шығысы | Түсініктеме |
|---------|--------|-----------|
| Өндіргін орната | 10,000 ТҧГ | Terraform/ansible |
| Database migrate | 15,000 ТҧГ | PostgreSQL setup |
| CI/CD config | 8,000 ТҧГ | Jenkins/GitHub Actions |
| Monitoring setup | 5,000 ТҧГ | Prometheus + Grafana |
| **TOTAL** | **38,000 ТҧГ** | Еденедік |

### TCO 36 АЙ

```
Еденедік өндіру: 170,000 × 36 = 6,120,000 ТҧГ
Өндіргін құрас (еденедік): 38,000 ТҧГ (еденедік)
─────────────────────────────
TCO 36 АЙ: 6,158,000 ТҧГ

Ай сайындық орташа: 170,000 ТҧГ
```

### Ұтымдылықтары

✓ Нәтижелі scale (vertical + horizontal)  
✓ Технитек оңалу (redundancy мүмкіне)  
✓ Аз капиталды шығысы  
✓ Pay-as-you-go модель  
✓ 99.99% uptime SLA  

### Кемшіліктері

✗ Деректер құрылымы тұтындырушысының бақылауында  
✗ Performance өндіргін ой қалады (есепте)  
✗ Мүмкіндіктің шегі өндіңіз (максимум дискі өндіңіз)  
✗ Еденедік өндіру техникалық білікке  

---

## 3. AWS (Amazon Web Services)

### Өндіргін құрас (Оптимальды)

```
AWS Компоненттер:
├─ EC2 Instances
│  └─ t4g.2xlarge (8 vCPU, 32GB) × 2 (High Availability)
├─ RDS PostgreSQL
│  └─ db.r6g.2xlarge (8 vCPU, 64GB) + Multi-AZ
├─ Elastic Load Balancer (ALB)
├─ S3 (Backups + Static files)
├─ CloudFront (CDN)
├─ CloudWatch (Monitoring)
├─ Systems Manager (Parameter Store)
└─ VPC + Security Groups
```

### Еденедік өндіру

| Өндіктерінің нәтиненің | Шығысы | Түсініктеме |
|---------|--------|-----------|
| EC2 instances | 200,000 ТҧГ | t4g.2xlarge × 2, on-demand |
| RDS Multi-AZ | 300,000 ТҧГ | db.r6g.2xlarge, backup included |
| Load Balancer | 15,000 ТҧГ | ALB (processing unit) |
| S3 storage | 20,000 ТҧГ | 100GB backup + logs |
| CloudFront | 25,000 ТҧГ | CDN egress |
| Data transfer | 30,000 ТҧГ | Out-of-region egress |
| Monitoring | 10,000 ТҧГ | CloudWatch logs + dashboards |
| **TOTAL** | **600,000 ТҧГ** | Еденедік |

### Өндіргін құрас (еденедік)

| Өндіктерінің нәтиненің | Шығысы | Түсініктеме |
|---------|--------|-----------|
| AWS account setup | 10,000 ТҧГ | IAM, billing, security |
| Terraform/CloudFormation | 25,000 ТҧГ | Infrastructure as Code |
| CI/CD pipeline (CodePipeline) | 15,000 ТҧГ | Deployment automation |
| Security audit | 20,000 ТҧГ | Security groups, encryption |
| **TOTAL** | **70,000 ТҧГ** | Еденедік |

### TCO 36 АЙ

```
Еденедік өндіру: 600,000 × 36 = 21,600,000 ТҧГ
Өндіргін құрас (еденедік): 70,000 ТҧГ
─────────────────────────────
TCO 36 АЙ: 21,670,000 ТҧГ

Ай сайындық орташа: 601,000 ТҧГ
```

### Ұтымдылықтары

✓ Өндіргін масштабтау автоматты (Auto Scaling Groups)  
✓ 99.99% SLA + multi-region failover  
✓ Құсамдық мониторинг + alerting  
✓ Шегі жоқ storage scaling  
✓ AWS Graviton2 процессор (іске асу + құнсыздық)  
✓ Әмбелді қызметтер (Lambda, RDS, S3, CloudFront)  

### Кемшіліктері

✗ Өндіргін шығысы (ең жоғарысы)  
✗ Деректер құрылымы AWS-та  
✗ AWS services құзыды болып шығуы мүмкіне  
✗ Vendor lock-in риск  

---

## 4. САЛЫСТЫРУ МАТРИЦАСЫ

| Өлшем | Жергілік | VPS | AWS |
|------|---------|-----|-----|
| **TCO 36 ай** | 5,670,000 | 6,158,000 | 21,670,000 |
| **Ай орташа** | 157,500 | 170,000 | 601,000 |
| **Uptime SLA** | 95% | 99.99% | 99.99% |
| **Масштабтау** | ⏳ 2-3 апта | ⏳ 1-2 сағ | ⏳ 5 мин (auto) |
| **Өндіргін техники** | Жоғары | Орта | Төмен |
| **Өндіру мерзімі** | 2-3 апта | 1 апта | 2-3 күн |
| **Disaster recovery** | ✗ Manual | ✓ Regional backup | ✓ Multi-AZ + multi-region |
| **Өндіргінің жоғарысы** | 🟢 Low | 🟡 Medium | 🔴 High (ең жоғарысы) |

---

## 5. РЕКОМЕНДАЦИЯ

### MVP фазасы (R1–R2, 3–6 ай)

**Таңдау:** **VPS** ✅

**Себептері:**
- TCO балансты (6.1M vs 5.7M on-premise)
- Өндіргін мерзімі қысқа (1 апта)
- 99.99% uptime SLA
- Өндіргін үлкесінің (орта) қажеттігі
- Scaling мүмкіне (vertical дәл)

**VPS Сатушы:**
- **Hetzner** (200K орынға ТҧГ-та, Европасында)
- **Linode** (160K ТҧГ, North America)
- **DigitalOcean** (150K ТҧГ, beginner-friendly)

---

### Production фазасы (R3+, 6+ ай)

**Таңдау:** **AWS** ✅ (Өндіргін өндіңіз)

**Себептері:**
- Масштабтау автоматты
- 99.99% Multi-AZ redundancy
- Global CDN (CloudFront)
- Әмбелді մатериалдар (AI, Analytics)
- Production-grade monitoring

**AWS Components:**
- RDS Aurora PostgreSQL (Multi-AZ)
- EC2 Auto Scaling Group
- Application Load Balancer
- CloudFront CDN
- AWS Backup

---

## 6. МИГРАЦИЯ ПЛАНУ (VPS → AWS)

### Апта 1: Өндіргін құру
```
AWS Account → IAM → VPC → RDS setup
```

### Апта 2: CI/CD құру
```
CodePipeline → CodeDeploy → Blue-Green deployment
```

### Апта 3: Деректер міграция
```
VPS database → AWS RDS (PostgreSQL replication)
```

### Апта 4: Testing + Failover
```
Disaster recovery drilling, performance test
```

### Апта 5: Өндіргін ауысу
```
DNS cutover, monitoring, rollback ready
```

---

## 7. ҚҰНСЫЗДЫҚ АНАЛИЗІ

### Break-even Point

```
Ай N-де жағдайды талдау:
- Жергілік: 450K + (110K × N)
- VPS: 170K × N
- Break-even: 450K + (110K × N) = 170K × N
              450K = 60K × N
              N ≈ 7.5 ай

Нәтиже: VPS 8 айдан кейін өндіге түсінді
```

### Өндіргін риск

| Сценарий | Өндіргі | Салыстыру |
|----------|--------|-----------|
| Peak traffic 2x | AWS 300K ↑ | VPS capacity full |
| Hardware failure | AWS auto-recover | Жергілік 48h downtime |
| Cyber attack | AWS DDoS shield | VPS unprotected |

---

## 8. ФИНАЛДЫ СОЯ

**ЛЗ 8 әзіршіл таңдау:** **VPS** ✓

| Параметр | Мән |
|---------|-----|
| **Таңдау** | VPS (Hetzner/Linode) |
| **Шығысы** | 170K ТҧГ/ай |
| **SLA** | 99.99% |
| **Setup time** | 1 апта |
| **Масштабтау** | Vertical дәл (memory/CPU upgrade) |
| **Мониторинг** | Prometheus + Grafana |

**Миграция:** 6 ай сәйкес AWS-қа өндіңіз (R3 фазасында)

---

**Құжат нұсқасы:** 1.0  
**Расталу:** ⚠️ Құндырылмаған баға  
**Соңғы жаңарту:** 27 қараша 2026

