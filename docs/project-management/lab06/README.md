# ЛЗ 6 — MONTE CARLO БОЛЖАМДАУ ҚОЙЫНДЫСЫ

**Дисциплина:** Управление IT-проектами  
**Зертханалық жұмыс:** №6  
**Жоба:** TechStore  
**Дата:** 27 қараша 2026 ж.

---

## ЖЫЛДАМДЫҒЫ ШАРТТАРЫ

### Система талабы

```
OS:        Windows 11 (PowerShell) или Linux (bash)
Python:    3.8+
Pip:       Последний версиясы
```

### Библиотека установка

Перед запуском, установить зависимости (одной командой):

```powershell
pip install pandas numpy matplotlib scipy seaborn jupyter -U
```

**Если ошибка `ModuleNotFoundError: No module named 'pandas'`:**

```powershell
# Вариант 1: Обновить pip
python -m pip install --upgrade pip

# Вариант 2: Установить каждую библиотеку отдельно
pip install pandas
pip install numpy
pip install matplotlib
pip install scipy
pip install seaborn
pip install jupyter

# Вариант 3: Использовать requirements.txt (если создан)
pip install -r requirements.txt
```

---

## ЗАПУСК СКРИПТОВ

### 1. Monte Carlo Demo (быстрая демонстрация)

```powershell
# Windows PowerShell
python docs/project-management/lab06/monte_carlo_demo.py

# Или из папки lab06
cd docs/project-management/lab06
python monte_carlo_demo.py
```

**Ожидаемый результат:**
```
============================================================
TechStore Monte Carlo Forecast - Demonstration
============================================================
Dataset Type: SYNTHETIC DEMONSTRATION
Simulations: 10000
Backlog Size: 18 items
Random Seed: 42

Throughput Statistics:
  Mean: 1.77 items/week
  Median: 2.00 items/week
  ...

FORECAST RESULTS
============================================================
P50 (50% probability): 10 weeks
P70 (70% probability): 11 weeks
P85 (85% probability): 12 weeks
P95 (95% probability): 14 weeks
```

---

### 2. Jupyter Notebook (интерактивная работа)

```powershell
# Windows PowerShell
jupyter notebook docs/project-management/lab06/forecast.ipynb

# Или из папки lab06
cd docs/project-management/lab06
jupyter notebook forecast.ipynb
```

**Результат:** Браузер откроется с интерактивным notebook. Нажать `Run All` (Ctrl+Shift+Enter) для выполнения всех ячеек.

---

## ФАЙЛЫ ОПИСАНИЕ

### Входные файлы

| Файл | Описание | Статус |
|------|---------|--------|
| `monte_carlo_demo.py` | Python скрипт (10000 симуляций) | ✅ Работает |
| `forecast.ipynb` | Jupyter Notebook (интерактивный) | ✅ Готов |
| `throughput.csv` | Синтетические данные (26 недель) | ✅ Встроено в скрипт |

### Выходные файлы (создаются при запуске)

| Файл | Описание |
|------|---------|
| `results/forecast-results.csv` | Таблица: P50, P70, P85, P95 для R1, R2, Full |
| `results/histogram.png` | Histogram распределения времени завершения |
| `results/cumulative-probability.png` | Cumulative probability curve |
| `results/scope-comparison.png` | График сравнения 3 scope'ов (R1, R1+R2, Full) |
| `results/execution-log.txt` | Лог выполнения (stdout) |

---

## КОМАНДЫ ДЛЯ WINDOWS POWERSHELL

### Быстрый запуск (3 команды)

```powershell
# 1. Установить библиотеки
pip install pandas numpy matplotlib scipy seaborn jupyter -U

# 2. Запустить Monte Carlo demo
python docs/project-management/lab06/monte_carlo_demo.py

# 3. Запустить Jupyter notebook (опционально)
jupyter notebook docs/project-management/lab06/forecast.ipynb
```

### Расширенный запуск (с логированием)

```powershell
# Запустить и сохранить лог в файл
python docs/project-management/lab06/monte_carlo_demo.py > docs/project-management/lab06/results/execution-log.txt 2>&1

# Проверить лог
Get-Content docs/project-management/lab06/results/execution-log.txt
```

### Создать результаты папку (если не существует)

```powershell
# Создать папку results
New-Item -ItemType Directory -Path docs/project-management/lab06/results -Force

# Проверить содержимое
Get-ChildItem docs/project-management/lab06/results
```

---

## ПАРАМЕТРЫ НАСТРОЙКИ

Если нужно изменить симуляцию, отредактировать `monte_carlo_demo.py`:

```python
# Строка ~15
SEED = 42              # Random seed (для воспроизводимости)
SIMULATIONS = 10000    # Количество симуляций (↑ точность, ↓ скорость)
BACKLOG_REMAINING = 18 # Оставшийся backlog (R1=8, R1+R2=13, Full=18)
```

**Примеры:**

```powershell
# Только R1 (8 историй, быстро)
# Измени в коде: BACKLOG_REMAINING = 8

# R1+R2 (13 историй, нормально)
# Измени в коде: BACKLOG_REMAINING = 13

# Все (18 историй, долго)
# Измени в коде: BACKLOG_REMAINING = 18
```

---

## TROUBLESHOOTING

### Ошибка: `ModuleNotFoundError: No module named 'pandas'`

```powershell
# Решение 1: Обновить pip и переустановить
python -m pip install --upgrade pip
pip install pandas numpy matplotlib

# Решение 2: Использовать virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install pandas numpy matplotlib scipy seaborn jupyter
```

### Ошибка: `Jupyter command not found`

```powershell
# Решение: Установить Jupyter явно
pip install jupyter -U

# Запустить notebook как модуль
python -m jupyter notebook docs/project-management/lab06/forecast.ipynb
```

### Ошибка: `Permission denied` при создании папки results

```powershell
# Решение: Запустить PowerShell от администратора, или создать вручную
mkdir docs/project-management/lab06/results
```

### Графики не сохраняются (PNG файлы пусты)

```powershell
# Проблема: Matplotlib backend не работает в PowerShell
# Решение: Добавить в код перед графиками:
# import matplotlib
# matplotlib.use('Agg')

# Или запустить из Jupyter (лучше)
jupyter notebook
```

---

## ОЖИДАЕМЫЕ РЕЗУЛЬТАТЫ

### Консоль вывод

```
============================================================
FORECAST RESULTS
============================================================
P50 (50% probability): 10 weeks
P70 (70% probability): 11 weeks
P85 (85% probability): 12 weeks
P95 (95% probability): 14 weeks
Mean: 10.6 weeks
Median: 10.0 weeks

Probability of Completion by Week:
  Week 2: 0.0%
  Week 4: 0.0%
  Week 6: 0.1%
  Week 8: 11.2%
  Week 10: 51.5%
```

### CSV результаты (forecast-results.csv)

```csv
backlog,p50,p70,p85,p95,mean,median
8,5,6,7,8,5.3,5.0
13,8,10,11,12,8.5,8.0
18,10,11,12,14,10.6,10.0
```

### Графики (PNG файлы)

- `histogram.png` — Distribution завершения времени
- `cumulative-probability.png` — S-curve вероятности
- `scope-comparison.png` — Comparisons R1 vs R1+R2 vs Full

---

## ИНТЕРПРЕТАЦИЯ РЕЗУЛЬТАТОВ

### Что означает P85?

P85 = 85-й процентиль = 85% вероятность завершения за это время

Пример: P85 = 12 недель для 18 историй
→ 85% вероятность завершить за 12 недель
→ 15% вероятность потребуется > 12 недель

### Как выбрать оценку для планирования?

| Используй | Когда | Пример |
|----------|-------|--------|
| **P50** | Оптимистично | "Вероятно завершим за..." |
| **P70** | Реалистично | Внутренний дедлайн |
| **P85** | Консервативно | Stakeholder commitment |
| **P95** | Очень консервативно | Critical deadline |

**Для TechStore:** Используем P85 (11 недель для R1+R2) = 95% вероятность за 15 недель ✅

---

## ДОПОЛНИТЕЛЬНО

### Пересчитать forecast после неделя 5

Когда получишь реальные данные throughput:

```powershell
# 1. Создать новый файл throughput-real.csv с реальными данными
# 2. Изменить monte_carlo_demo.py для чтения из файла
# 3. Пересчитать симуляцию

python docs/project-management/lab06/monte_carlo_demo.py
```

### Экспортировать результаты в Excel

```powershell
# Результаты уже в CSV. Открыть в Excel:
.\docs\project-management\lab06\results\forecast-results.csv
```

### Создать презентацию

Результаты PNG графиков можно вставить в PowerPoint/Google Slides для презентации stakeholders.

---

## ДАННЫЕ СИНТЕТИЧНЫЕ?

✅ **ДА.** Forecast базируется на synthetic demonstration data.

**Limitations:**
- ⚠️ Throughput data: Randomly generated (not real TechStore history)
- ⚠️ Forecast accuracy: ±20–30% (не абсолютная истина)
- ⚠️ External factors: Болезни, отпуска, delays не учтены

**Когда пересчитать:**
- После неделя 5 (получить реальный throughput)
- Если velocity отклоняется > 20%
- Если добавляются новые requirements

---

## КОНТАКТЫ & ПОДДЕРЖКА

| Параметр | Значение |
|----------|----------|
| **Автор** | Мархулан Жанпейс |
| **Дата** | 27 қараша 2026 ж. |
| **Версия** | 1.0 |
| **Статус** | Демонстрационный |

**Вопросы?** Уточни requirements и пересчитаем forecast.

---

**Құжат нұсқасы:** 1.0  
**Соңғы жаңарту:** 27 қараша 2026 ж.

