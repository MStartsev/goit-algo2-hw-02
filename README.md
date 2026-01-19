# «Основи аналізу та алгоритмічні стратегії»

## Завдання 1. Пошук максимального та мінімального елементів

Реалізуйте функцію, яка знаходить максимальний та мінімальний елементи в масиві, використовуючи метод «розділяй і володарюй».

## Завдання 2. Оптимізація черги 3D-принтера в університетській лабораторії

Розробіть програму для оптимізації черги завдань 3D-друку з урахуванням
пріоритетів та технічних обмежень принтера, використовуючи жадібний алгоритм.

### Опис завдання

1. Використовуйте вхідні дані у вигляді списку завдань на друк, де кожне
   завдання містить: ID, об'єм моделі, пріоритет та час друку.

2. Реалізуйте основну функцію `optimize_printing`, яка буде:

- Враховувати пріоритети завдань.
- Групувати моделі для одночасного друку.
- Перевіряти обмеження об'єму та кількості.
- Розраховувати загальний час друку.
- Повертати оптимальний порядок друку.

3. Виведіть оптимальний порядок друку та загальний час виконання всіх завдань.

### Технічні умови

1. Очікуваний формат виведення функції `optimize_printing`:

```python
{
    "print_order": ["M1", "M2", "M3"], # порядок друку завдань "total_time": 360 #загальний час у хвилинах
}
```

2. Формат вхідних даних для завдань:

```python
print_jobs = [ {
"id": str, # унікальний ідентифікатор "volume": float, # об'єм в см³ (> 0)
"priority": int, # пріоритет (1, 2 або 3) "print_time": int # часдруку в хвилинах (> 0)
} ]
```

3. Формат обмежень принтера:

```python
printer_constraints = { "max_volume": float, # максимальний об'єм для друку
"max_items": int # максимальна кількість моделей }
```

4. Пріоритети завдань:

- 1 (найвищий) — Курсові/дипломні роботи
- 2 — Лабораторні роботи
- 3 (найнижчий) — Особисті проєкти

### Шаблон програми

```python
from typing import List, Dict from dataclasses import dataclass

@dataclass class PrintJob: id: str volume: float priority: int print_time: int

@dataclass class PrinterConstraints: max_volume: float max_items: int

def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict: """
Оптимізує чергу 3D-друку згідно з пріоритетами та обмеженнями принтера

    Args:
        print_jobs: Список завдань на друк
        constraints: Обмеження принтера

    Returns:
        Dict з порядком друку та загальним часом
    """
    # Тут повинен бути ваш код

    return {
        "print_order": None,
        "total_time": None
    }

# Тестування

def test_printing_optimization(): # Тест 1: Моделі однакового пріоритету
test1_jobs = [ {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
{"id": "M2", "volume": 150, "priority": 1, "print_time": 90}, {"id": "M3",
"volume": 120, "priority": 1, "print_time": 150} ]

    # Тест 2: Моделі різних пріоритетів
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},  # лабораторна
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},  # дипломна
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}  # особистий проєкт
    ]

    # Тест 3: Перевищення обмежень об'єму
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин")

    print("\\nТест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин")

    print("\\nТест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")

if **name** == "**main**": test_printing_optimization()
```

Очікуваний результат:

```python
Тест 1 (однаковий пріоритет): Порядок друку: ['M1', 'M2', 'M3'] Загальний час:
270 хвилин

Тест 2 (різні пріоритети): Порядок друку: ['M2', 'M1', 'M3'] Загальний час: 270
хвилин

Тест 3 (перевищення обмежень): Порядок друку: ['M1', 'M2', 'M3'] Загальний час:
450 хвилин
```
