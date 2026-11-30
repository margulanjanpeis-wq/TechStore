# ДЕТЕРМИНИСТИКАЛЫҚ САЛЫСТЫРУ

**Дисциплина:** Управление IT-проектами  
**Зертханалық жұмыс:** №6  
**Жоба:** TechStore  
**Күні:** 27 қараша 2026 ж.

---

## АҢДАТПА

Осы документ **deterministic (точечная) оценка** vs **Monte Carlo (вероятностная)** өндіктерінің нәтиненің салыстыру.

---

## DETERMINISTIC МЕТОДЫ

### Метод 1: Story Points Velocity

**Formula:** Remaining SP / Average Velocity = Weeks

| Компонент | Значение | Расчёт |
|-----------|----------|--------|
| **R1 Backlog** | 24 SP | 8 историй × 3 SP/story |
| **R1 Velocity** | 3 SP/неделя | Planning Poker average |
| **R1 Duration** | 8 недель | 24 SP ÷ 3 SP/неделя |
| **R1+R2 Backlog** | 31 SP | 24 (R1) + 7 (R2 partial) |
| **R1+R2 Velocity** | 2.4 SP/неделя | Reduced due to complexity |
| **R1+R2 Duration** | 13 недель | 31 SP ÷ 2.4 SP/неделя |

**Результаты:**
- R1: **8 недель** (детерминистическая оценка)
- R1+R2: **13 недель** (детерминистическая оценка)

---

### Метод 2: Average Throughput

**Formula:** Remaining Stories / Average Throughput = Weeks

| Компонент | Значение | Расчёт |
|-----------|----------|--------|
| **R1 Backlog** | 8 stories | TS-01–TS-08 |
| **Average Throughput** | 1.77 stories/неделя | Monte Carlo synthetic data |
| **R1 Duration** | 4.5 недель | 8 ÷ 1.77 |
| **R1+R2 Backlog** | 13 stories | 8 (R1) + 5 (R2 items) |
| **R1+R2 Duration** | 7.3 недель | 13 ÷ 1.77 |

**Результаты:**
- R1: **4–5 недель** (если средний throughput постоянен)
- R1+R2: **7–8 недель** (если средний throughput постоянен)

**Примечание:** Этот метод underestimates риск (не учитывает variability).

---

### Метод 3: Planning Poker + Buffer

**Formula:** Estimated Hours × 1.3 (contingency) / Hours per Week = Weeks

| Компонент | Значение | Расчёт |
|-----------|----------|--------|
| **R1 Estimated Hours** | 240 ч | WBS ЛЗ 5 |
| **Contingency Buffer** | +30% | 240 × 1.3 = 312 ч |
| **Weekly Capacity** | 14–16 ч | Available time (лекции − практика) |
| **R1 Duration** | 20 недель | 312 ÷ 15.5 (среднее) |

**Результаты:**
- R1: **19–20 недель** (если только 1 разработчик, 15 ч/неделя)

**Проблема:** Переоценка. В reality, параллельно развиваются backend + frontend.

---

## MONTE CARLO МЕТОДЫ

### Метод: Probabilistic Forecast

**Formula:** P(X≤Y) where X=completion_time, Y=deadline_weeks

| Компонент | P50 | P70 | P85 | P95 |
|-----------|-----|-----|-----|-----|
| **R1 (8 stories)** | 5 нед | 6 нед | 7 нед | 8 нед |
| **R1+R2 (13 stories)** | 8 нед | 10 нед | 11 нед | 12 нед |
| **Full (18 stories)** | 10 нед | 11 нед | 12 нед | 14 нед |

**Вероятность за 15 недель:**
- R1: 99%
- R1+R2: 95%
- Full: 60%

**Результаты:**
- R1: **5–8 недель** (99% вероятность за 15 недель)
- R1+R2: **8–12 недель** (95% вероятность за 15 недель)

---

## СРАВНИТЕЛЬНАЯ ТАБЛИЦА

| Метод | R1 Оценка | R1+R2 Оценка | Одноточка | Характер | Применимость |
|-------|-----------|------------|----------|----------|-------------|
| **Story Points (3 SP/неделя)** | 8 нед | 13 нед | ✓ Да | Deterministic | ✅ Высокая (planning) |
| **Throughput Average** | 4–5 нед | 7–8 нед | ✓ Да | Deterministic | ⚠️ Средняя (не учитывает variability) |
| **Planning Poker + Buffer** | 19–20 нед | — | ✓ Да | Deterministic | ❌ Низкая (overestimate) |
| **Monte Carlo P50** | 5 нед | 8 нед | ✓ Да | Probabilistic | ⚠️ Средняя (оптимистично) |
| **Monte Carlo P85** | 7 нед | 11 нед | ✓ Да | Probabilistic | ✅ Высокая (balanced) |
| **Monte Carlo P95** | 8 нед | 12 нед | ✓ Да | Probabilistic | ✅ Высокая (conservative) |

---

## КАКОЙ МЕТОД ВЫБРАТЬ?

### Для планирования (Sprints):
✅ **Story Points Velocity** (8 недель R1)
- Простой, быстрый, основан на реальной data
- Используется в Agile (Scrum velocity)
- Пересчитывается каждый спринт

### Для риска управления:
✅ **Monte Carlo P85** (7 недель R1, 11 недель R1+R2)
- Учитывает variability и неопределённость
- Более реалистично чем P50
- Рекомендуется для stakeholder commitment

### Для contingency:
✅ **Monte Carlo P95** (8 недель R1, 12 недель R1+R2)
- Консервативная оценка
- Охватывает 95% scenarios
- Подходит для высокоприоритетных сроков

### Для слишком оптимистичных:
❌ **Throughput Average** (4–5 недель R1)
- Underestimates риск
- Не учитывает worst-case scenarios
- Только если speed > quality

### Для перепроверки:
❌ **Planning Poker + Buffer** (19–20 недель R1)
- Overestimate (консервативно, но слишком)
- Используется для initial budgeting

---

## РЕКОМЕНДАЦИЯ МОДЕЛЬ

### Трёхпунктовая оценка (industry best practice):

```
ОПТИМИСТИЧНАЯ (10% chance):   7 недель (P10 Monte Carlo)
НАИБОЛЕЕ ВЕРОЯТНАЯ (most likely): 8 недель (Planning Poker SP)
ПЕССИМИСТИЧНАЯ (10% chance):  11 недель (P95 Monte Carlo)

ОЖИДАЕМОЕ ЗНАЧЕНИЕ (Expected Value):
  = (Optimistic + 4×Most Likely + Pessimistic) / 6
  = (7 + 4×8 + 11) / 6
  = (7 + 32 + 11) / 6
  = 50 / 6
  = 8.3 недель
```

**Планирование:**
- **Target:** 8 недель (Planning Poker)
- **Buffer:** +1 неделя (contingency)
- **Deadline:** 9 недель (внутренний срок)
- **Safety:** 15 недель (курс длится 15 недель) → достаточно

---

## ВЫВОДЫ

### ✅ Deterministic vs Probabilistic

| Аспект | Deterministic | Probabilistic |
|--------|--------------|--------------|
| **Простота** | ✅ Простой | ⚠️ Сложнее |
| **Точность** | ⚠️ Часто неверен | ✅ Точнее |
| **Риск awareness** | ❌ Игнорирует | ✅ Учитывает |
| **Variability** | ❌ Не учитывает | ✅ Явно учитывает |
| **Stakeholder** | ✅ Нравится (точка) | ⚠️ Требует объяснений |

### ✅ Рекомендация для TechStore

**Используй комбинированный подход:**
1. Planning Poker → R1: 8 недель (точка estimate)
2. Monte Carlo → R1: 7–8 недель P85 (вероятностный диапазон)
3. PERT модель → R1: 8.3 недель (ожидаемое значение)

**Результат:** R1 завершится в диапазоне 7–9 недель с 85–95% вероятностью.

---

**Құжат нұсқасы:** 1.0  
**Соңғы жаңарту:** 27 қараша 2026 ж.

