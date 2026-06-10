# goit-algo2-hw-02

Homework for the module **"Basics of Analysis and Algorithmic Strategies"**.

## Description

This project contains two independent tasks:

1. Finding the minimum and maximum elements in an array using the **divide and conquer** approach.
2. Optimizing a 3D printer queue using a **greedy algorithm**, while considering task priorities and printer constraints.

## Task 1: Minimum and Maximum Search

Implemented function:

```python
find_min_max(numbers)
```

The function:

- accepts a list of numbers;
- uses recursion;
- returns a tuple `(min, max)`;
- has `O(n)` time complexity.

## Task 2: 3D Printer Queue Optimization

Implemented function:

```python
optimize_printing(print_jobs, constraints)
```

The function:

- respects task priorities;
- groups models for simultaneous printing;
- checks printer limits by volume and item count;
- calculates the total printing time;
- returns the optimized printing order.

## Data Structures

The project uses `dataclass` for structured data:

```python
@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int
```

```python
@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int
```

## How to Run

Run the program from the terminal:

```bash
python main.py
```

## Expected Output

```text
Завдання 1:
Масив: [5, 2, 9, 1, 7, 3]
Мінімум і максимум: (1, 9)

Завдання 2:
Тест 1 (однаковий пріоритет):
Порядок друку: ['M1', 'M2', 'M3']
Загальний час: 270 хвилин

Тест 2 (різні пріоритети):
Порядок друку: ['M2', 'M1', 'M3']
Загальний час: 270 хвилин

Тест 3 (перевищення обмежень):
Порядок друку: ['M1', 'M2', 'M3']
Загальний час: 450 хвилин
```

## Project Structure

```text
goit-algo2-hw-02/
│
├── main.py
└── README.md
```

## Author

Created for the GoIT Neoversity course.
