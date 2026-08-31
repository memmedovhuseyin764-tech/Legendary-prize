# Sponsorship Program Guide

## Описание программы

Программа спонсорства разработана для решения проблемы доступности легендарных подарков для людей с ограниченными финансовыми возможностями.

## Как это работает

### Для пользователей (Получателей спонсорства)

1. **Регистрация** - создайте аккаунт и укажите свой доход
2. **Проверка eligibility** - система автоматически проверит, имеете ли вы право на спонсорство
3. **Создание запроса** - подайте запрос на спонсорство легендарного подарка
4. **Ожидание одобрения** - спонсор рассмотрит ваш запрос
5. **Получение подарка** - при одобрении вы получите доступ к подарку

### Для спонсоров

1. **Регистрация как спонсор** - создайте аккаунт спонсора
2. **Установление бюджета** - укажите месячный бюджет на спонсорство
3. **Просмотр запросов** - смотрите поступающие запросы на спонсорство
4. **Одобрение запросов** - выбирайте какие запросы одобрить
5. **Отслеживание** - следите за активными спонсоршипами

## Структура программы

### Классы

#### User
- `user_id` - уникальный идентификатор
- `username` - имя пользователя
- `income_tier` - уровень дохода (LOW_INCOME, MODERATE_INCOME, HIGH_INCOME)
- `email` - email адрес
- `is_eligible_for_sponsorship()` - проверка eligibility

#### Sponsor
- `sponsor_id` - уникальный идентификатор
- `username` - имя спонсора
- `sponsorship_budget` - месячный бюджет
- `get_available_budget()` - получить доступный бюджет

#### SponsorshipRequest
- `request_id` - уникальный ID запроса
- `user_id` - ID пользователя
- `prize_name` - название подарка
- `prize_cost` - стоимость подарка
- `reason` - причина запроса
- `status` - статус (PENDING, APPROVED, ACTIVE, COMPLETED)

#### SponsorshipProgram
Основной класс для управления программой

### Методы

```python
# Регистрация
program.register_user(user_id, username, income_tier, email)
program.register_sponsor(sponsor_id, username, email, sponsorship_budget)

# Работа с запросами
program.create_sponsorship_request(user_id, prize_name, prize_cost, reason)
program.approve_request(request_id, sponsor_id)
program.activate_sponsorship(request_id)
program.complete_sponsorship(request_id)

# Получение информации
program.get_pending_requests()
program.get_user_requests(user_id)
program.get_sponsor_active_sponsorships(sponsor_id)
program.get_statistics()
```

## Статусы спонсорства

- **PENDING** - запрос создан, ожидает одобрения
- **APPROVED** - спонсор одобрил запрос
- **ACTIVE** - спонсорство активно
- **COMPLETED** - спонсорство завершено
- **REJECTED** - запрос отклонен

## Уровни доходов

- **LOW_INCOME** - низкий доход (имеет право на спонсорство)
- **MODERATE_INCOME** - средний доход (имеет право на спонсорство)
- **HIGH_INCOME** - высокий доход (не имеет права на спонсорство)

## Пример использования

```python
from sponsorship_program import SponsorshipProgram, UserTier

# Создать программу
program = SponsorshipProgram()

# Зарегистрировать пользователя
user = program.register_user(
    user_id="user1",
    username="john_doe",
    income_tier=UserTier.LOW_INCOME,
    email="john@example.com"
)

# Зарегистрировать спонсора
sponsor = program.register_sponsor(
    sponsor_id="sponsor1",
    username="generous_user",
    email="sponsor@example.com",
    sponsorship_budget=1000.0
)

# Создать запрос на спонсорство
request = program.create_sponsorship_request(
    user_id="user1",
    prize_name="Legendary Dragon Sword",
    prize_cost=500.0,
    reason="I love games but can't afford premium items"
)

# Одобрить запрос
program.approve_request(request.request_id, "sponsor1")

# Активировать спонсорство
program.activate_sponsorship(request.request_id)

# Завершить спонсорство
program.complete_sponsorship(request.request_id)

# Получить статистику
stats = program.get_statistics()
print(stats)
```

## Тестирование

Для запуска тестов:

```bash
python test_sponsorship.py
```

## Планы улучшения

- [ ] Добавить систему рейтингов спонсоров
- [ ] Реализовать уведомления по email
- [ ] Добавить историю спонсорства
- [ ] Реализовать систему репутации пользователей
- [ ] Добавить API для интеграции
- [ ] Создать веб-интерфейс

## Контрибьютинг

Приглашаем всех внести свой вклад в развитие программы! Пожалуйста, создайте pull request с вашими предложениями.
