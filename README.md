# Задача 3: Калькулятор скидки

**Студент:** Басацкая В.

**Постановка задачи (скопирована из списка):** Реализуйте:

```python
# main.py
def apply_percent(price: float, percent: float) -> float:
    ...

def apply_fixed(price: float, amount: float) -> float:
    ...

def best_discount(price: float, percent: float, amount: float) -> float:
    """Вернуть минимальную итоговую цену из двух способов; цена не ниже 0."""
    ...
```

Ошибки: отрицательная цена / процент вне `[0, 100]` / отрицательная фиксированная скидка — через `ValueError`.
BDD: процент выгоднее fixed, fixed выгоднее, граничные 0 и 100 %.

## Правила реализации

| Функция | Правило | Ошибка |
|---|---|---|
| `apply_percent` | `price * (1 - percent / 100)`, процент от 0 до 100 включительно | `price < 0` → `price must be >= 0`; `percent` вне `[0, 100]` → `percent must be in [0, 100]` |
| `apply_fixed` | `max(0.0, price - amount)` — цена не уходит в минус | `price < 0` → `price must be >= 0`; `amount < 0` → `amount must be >= 0` |
| `best_discount` | `min(apply_percent(...), apply_fixed(...))` | Ошибки двух helper-функций пробрасываются наружу |

## Структура репозитория

| Файл | Содержание |
|---|---|
| `main.py` | Реализация трёх функций и трёх внутренних валидаторов |
| `tests/test_main.py` | 22 классических юнит-теста (`pytest`, в т.ч. параметризованные) |
| `features/discount.feature` | 7 сценариев Gherkin на русском (`# language: ru`) |
| `tests/test_discount_bdd.py` | Привязка шагов через `pytest-bdd` |
| `pytest.ini` | Маркеры `unit` и `bdd`, `testpaths`, `pythonpath` |
| `requirements.txt` | `pytest`, `pytest-bdd` |

## Установка зависимостей

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux / macOS:
source .venv/bin/activate

python -m pip install -r requirements.txt
```

## Запуск юнит-тестов

```bash
python -m pytest -m unit -q
```

Результат:

```text
......................                                                   [100%]
22 passed, 7 deselected in 0.07s
```

## Запуск BDD

```bash
python -m pytest -m bdd -q
```

Результат:

```text
.......                                                                  [100%]
7 passed, 22 deselected in 0.06s
```

Все тесты вместе:

```bash
python -m pytest -q
# 29 passed in 0.08s
```

Сценарии в `features/discount.feature`: процент выгоднее фиксированной скидки, fixed выгоднее процента, 0 %, 100 %, скидка больше цены, процент вне диапазона, отрицательная fixed-скидка. Шаги реально вызывают `best_discount` — это не просто документация.

## Red → Green → Refactor (коротко, на конкретных функциях)

**1. RED (test-first).** Сначала в `main.py` были только стабы `...`, а тесты уже написаны. Прогон дал `29 failed`. Примеры падений:

- `test_apply_percent_typical_discount`: `assert None == 800.0` — функция ещё ничего не возвращала.
- `test_apply_percent_rejects_percent_outside_range[150.0]`: `DID NOT RAISE ValueError`.
- BDD-сценарий «Процент выгоднее фиксированной скидки»: `итоговая цена равна 800` не выполнилось (`outcome = ('ok', None)`).

**2. GREEN.** Написал минимальную реализацию: формулу процента, `max(0.0, price - amount)` для fixed и `min(...)` для выбора лучшей цены. После этого `29 passed` — и юнит, и BDD стали зелёными.

**3. REFACTOR.** Заметил дублирование проверки цены в двух функциях и вынес `_validate_price`, `_validate_percent`, `_validate_amount`. Сообщения об ошибках оставил прежними, чтобы не ломать BDD-шаг «возникает ошибка …». Повторный прогон: `29 passed`. Поведение не изменилось, код стал легче поддерживать.

**Что дал такой порядок:** BDD-сценарии сформулированы до кода, поэтому границы (0 % / 100 %) и ошибки зафиксированы как требования, а не как побочные эффекты реализации.
