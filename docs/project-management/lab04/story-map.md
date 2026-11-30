# STORY MAP — ПАЙДАЛАНУ СӘЙӘСІ

**Дисциплина:** Управление IT-проектами  
**Зертханалық жұмыс:** №4  
**Жоба:** TechStore  
**Күні:** 27 қараша 2026 ж.

---

## ПАЙДАЛАНУ СӘЙӘСІНІҢ ЖАЛПЫ КӨРІНІСІ

TechStore электронды сауда платформасын пайдалану қайта-қайта келесі сегіз қадамнан өтеді:

```
1. Сайтқа кіру
   ↓
2. Өндіктерінің нәтиженің барлығын қарау (каталог)
   ↓
3. Товарлар іздеу немесе фильтрлеу
   ↓
4. Таңдалған товарды шетел (детальді көру)
   ↓
5. Товарды корзынаға қосу
   ↓
6. Корзынаны рөлі (бағаны, санын қарау)
   ↓
7. Заказды оформлеу
   ↓
8. Заказдың статусын қарау
```

---

## STORY MAP МАТРИЦА

| **User Activity** | **Описание** | **R1 (MVP)** | **R2** | **R3** |
|------------------|------------|------------|--------|--------|
| **Вход в систему** | Sign up, Login | TS-01, TS-02 | — | — |
| **Поиск товаров** | Просмотр каталога, фильтр, поиск | TS-03, TS-04 | — | — |
| **Выбор товара** | Просмотр деталей товара | Included | — | — |
| **Корзина** | Добавление, просмотр корзины | TS-05, TS-06 | — | — |
| **Оформление заказа** | Checkout, оплата | TS-07 | TS-11 (admin) | TS-18 (export) |
| **Отслеживание** | Статус заказа | TS-08 | — | — |
| **Администрирование** | Управление товарами/пользователями | — | TS-09, TS-10 | — |
| **Поддержка & Мониторинг** | Chatbot, система мониторинга | — | — | TS-13, TS-12 |

---

## RELEASE ПЛАНИРОВАНИЕ

### RELEASE 1 (MVP) — НЕДЕЛЯ 1–8

**Объем:** 8 User Stories (TS-01 – TS-08)  
**Цель:** Базовая функциональность электронной коммерции

#### Поток пользователя (R1):

```
START
  │
  ├─► TS-01: Регистрация пользователя
  │     • Email валидация
  │     • Password хеширование
  │     • Профиль создание
  │
  ├─► TS-02: Вход в систему
  │     • JWT токен
  │     • Session управление
  │
  ├─► TS-03: Просмотр каталога
  │     • 80+ товаров
  │     • Paginated view
  │
  ├─► TS-04: Поиск товаров
  │     • Фильтр по категории
  │     • Быстрая индексация (< 2 сек)
  │
  ├─► TS-05: Добавление в корзину
  │     • localStorage хранилище
  │     • Quantity + Price расчет
  │
  ├─► TS-06: Просмотр корзины
  │     • Итоговая сумма
  │     • Удаление товаров
  │
  ├─► TS-07: Оформление заказа
  │     • Доставка адрес
  │     • Платежная информация
  │     • Заказ создание в БД
  │
  └─► TS-08: Отслеживание статуса
        • OrderStatus экран
        • Email уведомление
        
END (MVP COMPLETE)
```

**Вероятность завершения:** 99% за 15 недель (ЛЗ 6 прогноз)

---

### RELEASE 2 (ADMIN) — НЕДЕЛЯ 9–13

**Объем:** 5 User Stories (TS-09 – TS-13)  
**Цель:** Администраторские функции + AI поддержка

#### Добавленные функции:

```
R1 BASE
  │
  ├─► TS-09: Admin — Управление товарами
  │     • CRUD операции
  │     • Bulk import/export
  │     • Inventory tracking
  │
  ├─► TS-10: Admin — Управление пользователями
  │     • User role management
  │     • Ban/suspend функционал
  │
  ├─► TS-11: Admin — Управление заказами
  │     • Order status update
  │     • Fulfillment tracking
  │
  ├─► TS-12: Мониторинг — Система статус
  │     • Dashboard KPI
  │     • Telegram Bot alerts
  │
  └─► TS-13: AI Chatbot — Q&A поддержка
        • FAQ базирована
        • Простой NLP
        
R1 + R2 (ADMIN COMPLETE)
```

**Вероятность завершения:** 95% за 15 недель (ЛЗ 6 прогноз)

---

### RELEASE 3 (ADVANCED) — НЕДЕЛЯ 14–20

**Объем:** 5 User Stories (TS-14 – TS-18)  
**Цель:** Расширенная функциональность

#### Будущие функции:

```
R1 + R2 BASE
  │
  ├─► TS-14: API документация
  │     • OpenAPI/Swagger
  │     • 3rd-party интеграция
  │
  ├─► TS-15: E2E тестирование
  │     • Selenium/Cypress
  │     • Performance baseline
  │
  ├─► TS-16: Профиль пользователя
  │     • Order history
  │     • Wishlist
  │
  ├─► TS-17: Email уведомления
  │     • Order confirmation
  │     • Shipping updates
  │
  └─► TS-18: Экспорт отчетов
        • Admin analytics
        • CSV/PDF export
        
FULL PLATFORM (R1+R2+R3)
```

**Вероятность завершения:** 60–92% за 15 недель (зависит от R1+R2 прогресса)

**Статус:** 🟡 РЕКОМЕНДУЕТСЯ ОТЛОЖИТЬ на второй фазу (ЛЗ 5 capacity анализ)

---

## ПАЙДАЛАНУ ПУТЬ ВИЗУАЛИЗАЦИЯ

### Позитивный сценарий (Happy Path):

```
┌─ Новый пользователь ──────────────────────────────────────┐
│                                                             │
│ 1. Сайт открыть                                            │
│    ↓                                                        │
│ 2. Регистрацию (TS-01)        [Email ✓ Pass ✓]           │
│    ↓                                                        │
│ 3. Вход (TS-02)              [Login ✓ Token ✓]            │
│    ↓                                                        │
│ 4. Каталог открыть (TS-03)    [80+ товаров ✓]             │
│    ↓                                                        │
│ 5. Поиск (TS-04)             [Filter ✓ 2sec ✓]            │
│    ↓                                                        │
│ 6. Товар выбрать                                           │
│    ↓                                                        │
│ 7. Корзина добавить (TS-05)   [Item + Price ✓]            │
│    ↓                                                        │
│ 8. Корзину рёл (TS-06)        [Total ✓ Delete ✓]          │
│    ↓                                                        │
│ 9. Checkout (TS-07)          [Address ✓ Pay ✓]            │
│    ↓                                                        │
│ 10. Заказ подтверждение      [Order # ✓ Email ✓]          │
│    ↓                                                        │
│ 11. Статус отслеживание (TS-08) [Status ✓]                │
│    ↓                                                        │
│ ✅ ПОКУПКА ЗАВЕРШЕНА                                       │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Негативный сценарий (Edge Cases):

```
❌ ОШИБКИ И ВОССТАНОВЛЕНИЕ:

1. Регистрация:
   • Email уже существует → Error TS-01
   • Password слабый → Error TS-01
   • Восстановление: Re-enter

2. Вход:
   • Invalid credentials → Error TS-02
   • Session expired → Re-login TS-02
   • 2FA поддержка (будущее)

3. Поиск:
   • Товар не найден → "No results"
   • Filter timeout → Fallback на весь каталог
   • Performance: < 2 sec (TS-04)

4. Оформление:
   • Invalid address → Error TS-07
   • Payment declined → Retry TS-07
   • Network error → Save draft

5. Мониторинг:
   • API down → Telegram alert (TS-12)
   • Database error → Graceful degradation
   • Recovery time < 5 min
```

---

## DEPENDENCIES И РИСКИ

### Critical Path (R1):

```
TS-01 (Reg) → TS-02 (Login) → TS-03 (Catalog)
                              ↓
                          TS-04 (Search)
                              ↓
                          TS-05 (Add Cart)
                              ↓
                          TS-06 (View Cart)
                              ↓
                          TS-07 (Checkout)
                              ↓
                          TS-08 (Track Order)
```

### Параллельные треки (R1):

- **User Flow:** TS-01, TS-02, TS-05, TS-06, TS-07, TS-08
- **Catalog Flow:** TS-03, TS-04
- **Backend:** Database, Authentication, Payment integration

### Внешние зависимости:

| Зависимость | Владелец | Риск | Смягчение |
|-------------|----------|------|----------|
| Payment Gateway (Stripe/Kaspi) | 3rd-party | Integration delay | Mock payment для тестирования |
| Email сервис (SendGrid) | 3rd-party | Rate limit | Queue management |
| Database (PostgreSQL) | Infrastructure | Performance | Indexing strategy |
| Telegram Bot API | External | API changes | Polling fallback |

---

## ACCEPTANCE CRITERIA ПО РЕЛИЗАМ

### R1 (MVP) ГОТОВНОСТЬ:
- ✅ TS-01 – TS-08 завершены и протестированы
- ✅ Unit test coverage > 70%
- ✅ E2E сценарии пройдены (happy path)
- ✅ Документация готова
- ✅ Performance < 2 sec для каталога

### R2 (ADMIN) ГОТОВНОСТЬ:
- ✅ TS-09 – TS-13 завершены
- ✅ Admin dashboard работает
- ✅ Telegram alerts действуют
- ✅ Интеграционные тесты пройдены

### R3 (ADVANCED) ГОТОВНОСТЬ:
- ✅ TS-14 – TS-18 завершены
- ✅ API документация актуальна
- ✅ E2E coverage > 85%
- ✅ Performance benchmark установлен

---

**Құжат нұсқасы:** 1.0  
**Соңғы жаңарту:** 27 қараша 2026 ж.

