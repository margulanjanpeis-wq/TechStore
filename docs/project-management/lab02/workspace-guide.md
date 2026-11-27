# GITHUB PROJECTS ҚҰРЫЛЫМЫ - TECHSTORE

**Дисциплина:** Управление IT-проектами  
**Зертханалық жұмыс:** №2  
**Репозиторий:** https://github.com/margulanjanpeis-wq/TechStore  
**Күні:** 27 қараша 2026 ж.

---

## ДОСА ҚҰРЫЛЫМЫ

**Атауы:** TechStore: Hybrid Delivery Board  
**Түрі:** Kanban (ішінара автоматизация)  
**Мақсаты:** ЛЗ 1-15 қызмет бойынша прогресс бақылау

---

## СТАТУСТАР (COLUMNS)

| Статус | WIP лимиті | Мақсаты |
|--------|-----------|--------|
| **Backlog** | ∞ | Іске асырмау дейін өндіктер |
| **Ready** | 5 | Анықталған, іске асырмаға дайын |
| **In Progress** | 2 | Ағымдағы іске асыру |
| **Review** | 1 | Self-review (код, құжаттама) |
| **Blocked** | ∞ | Депенденция немесе проблема |
| **Done** | ∞ | Лаб отчетына енгізілген |

**Ескерту:** WIP бақылау вручную (GitHub Projects автоматты лимит құяды емес)

---

## ЗАДАЧ ҚҰРЫЛЫМЫ

### ЛЗ 4: User Stories (15–20 story)

**Формат: Given–When–Then**

```
Лауазымы: [ЛЗ 4] User story: Өндіктерінің нәтижесі

Given: TechStore жүйесінің
When: Пайдалану деректері жазылды
Then: Acceptance criteria анықталды

Acceptance Criteria:
1. 15–20 user story құру
2. Әрбір story 3+ критерийі
3. Given–When–Then форматты
```

### Задач типы

- 📖 **Story** - пайдалану деректері
- ✅ **Task** - техникалық іс-әрекет
- 📝 **Documentation** - құжаттау
- 🐛 **Bug** - мәселе

---

## PRIORITY ЖӘНЕ SCHEDULE

### Priority маркеры

- 🔴 **Critical** - лаб нәтиженің міндетті
- 🟠 **High** - лаб ішінде міндетті
- 🟡 **Medium** - қосымша ұсын
- 🟢 **Low** - nice-to-have

### Мерзім бақылау

- **Target date:** Лаб нөмері
- **Assigned:** @margulanjanpeis-wq
- **Labels:** ЛЗ1, ЛЗ2, ... ЛЗ15

---

## DEFINITION OF READY (DoR)

Задача Ready статусына көшу дейін:

- [ ] Өндіктерінің мақсаты анық
- [ ] Acceptance criteria жазылды (3+ критерий)
- [ ] Депенденциялары анықталды
- [ ] No blockers

---

## DEFINITION OF DONE (DoD)

### Код үшін DoD

- [ ] Код жазылды
- [ ] Self-review өтті
- [ ] Linting passed (eslint/pylint)
- [ ] Тестілеу: manual ✅
- [ ] Main branch-ке merged

### Құжаттау үшін DoD

- [ ] Markdown/Word құжаттар жазылды
- [ ] Лаб отчетына енгізілді
- [ ] Spelling/grammar тексерілді
- [ ] GitHub репозиторийге commit болды

---

## ЛЗ РИТМІ

### Еденедік орындалу (1 ЛЗ = 1 апта)

**Дү 1 (Дс):** Планирование  
→ Ready items pull, Backlog қарай

**Дү 2-4 (Сс-Бс):** Өндіру  
→ In Progress → Review → Done

**Дү 5 (Дм):** Завершение + Lessons learned  
→ Лаб отчеты жасау

---

## RETROSPECTIVE

**Әрбі ЛЗ сөзсіз:**
- ✅ Не жақсы болды?
- ❌ Не проблема болды?
- 🔧 Келесі ЛЗ-на қалай көмек?

**Құжаттау:** GitHub issues comment

---

## ҚАЙТА ҚҰРУ ҚАДАМДАРЫ

⚠️ **Статусы:** 📋 Құжаттаушылық (әлі құрылмаған)

1. GitHub Projects ашу (Kanban template)
2. 6 column құру (Backlog, Ready, In Progress, Review, Blocked, Done)
3. Labels қосу (ЛЗ1-15, priority, type)
4. Backlog толтыру (ЛЗ 3-5 stories)
5. Automation rules: none (manual control)
6. Wiki GitHub-та құжаттау

---

## ЕСКЕРТУ

⚠️ **Индивидуалды жоба:**
- Бір өндіру (self-assign)
- PO немесе team üyeleri жоқ
- PR review: өзіне review
- Тест нәтижелері: manual ғана (automated CI жоқ)

✅ **Келесі ЛЗ:**
- ЛЗ 3: GitHub Projects құру
- ЛЗ 4: User stories pull

---

**Құжат нұсқасы:** 1.0  
**Статусы:** 📋 Құжаттаушылық  
**Соңғы жаңарту:** 27 қараша 2026 ж.
