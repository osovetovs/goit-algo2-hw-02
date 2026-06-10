from dataclasses import dataclass
from typing import Dict, List, Tuple


def find_min_max(numbers: List[float]) -> Tuple[float, float]:
    if not numbers:
        raise ValueError("List cannot be empty")

    if len(numbers) == 1:
        return numbers[0], numbers[0]

    if len(numbers) == 2:
        if numbers[0] < numbers[1]:
            return numbers[0], numbers[1]
        return numbers[1], numbers[0]

    middle = len(numbers) // 2

    left_min, left_max = find_min_max(numbers[:middle])
    right_min, right_max = find_min_max(numbers[middle:])

    return min(left_min, right_min), max(left_max, right_max)


@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    jobs = [PrintJob(**job) for job in print_jobs]
    printer = PrinterConstraints(**constraints)

    jobs.sort(key=lambda job: job.priority)

    print_order = []
    total_time = 0

    current_group = []
    current_volume = 0

    for job in jobs:
        if job.volume > printer.max_volume:
            raise ValueError(f"Job {job.id} exceeds printer max volume")

        can_add_to_group = (
            len(current_group) < printer.max_items
            and current_volume + job.volume <= printer.max_volume
        )

        if can_add_to_group:
            current_group.append(job)
            current_volume += job.volume
        else:
            print_order.extend(item.id for item in current_group)
            total_time += max(item.print_time for item in current_group)

            current_group = [job]
            current_volume = job.volume

    if current_group:
        print_order.extend(item.id for item in current_group)
        total_time += max(item.print_time for item in current_group)

    return {
        "print_order": print_order,
        "total_time": total_time
    }


def test_find_min_max():
    numbers = [5, 2, 9, 1, 7, 3]

    result = find_min_max(numbers)

    print("Завдання 1:")
    print(f"Масив: {numbers}")
    print(f"Мінімум і максимум: {result}")


def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
    ]

    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("\nЗавдання 2:")

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин")

    print("\nТест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин")

    print("\nТест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")


if __name__ == "__main__":
    test_find_min_max()
    test_printing_optimization()