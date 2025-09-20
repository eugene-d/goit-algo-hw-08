import heapq
from typing import List

def min_cable_connection_cost(cables: List[int]) -> int:
    """Знаходить мінімальну вартість з'єднання кабелів"""
    if len(cables) <= 1:
        return 0

    heapq.heapify(cables)
    total_cost = 0

    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        connection_cost = first + second
        total_cost += connection_cost

        heapq.heappush(cables, connection_cost)

    return total_cost

def test_min_cable_connection_cost() -> None:
    print("Тестування функції min_cable_connection_cost:")

    print(f"Порожній список: {min_cable_connection_cost([])}")

    print(f"Один кабель [5]: {min_cable_connection_cost([5])}")

    print(f"Два кабелі [3, 4]: {min_cable_connection_cost([3, 4])}")

    test_cables = [4, 3, 2, 6]
    result = min_cable_connection_cost(test_cables.copy())
    print(f"Основний приклад [4, 3, 2, 6]: {result}")

    print(f"Однакові довжини [2, 2, 2, 2]: {min_cable_connection_cost([2, 2, 2, 2])}")

    big_cables = [10, 20, 30]
    print(f"Великі числа [10, 20, 30]: {min_cable_connection_cost(big_cables.copy())}")

    many_cables = [1, 2, 3, 4, 5]
    print(f"П'ять кабелів [1, 2, 3, 4, 5]: {min_cable_connection_cost(many_cables.copy())}")

def run_task_algorithm() -> None:
    print("\nПокрокова демонстрація:")
    cables = [4, 3, 2, 6]
    print(f"Початкові кабелі: {cables}")

    heapq.heapify(cables)
    print(f"Після heapify: {cables}")

    total_cost = 0
    step = 1

    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)
        cost = first + second
        total_cost += cost

        print(f"Крок {step}: З'єднуємо {first} + {second} = {cost}")
        print(f"  Поточна вартість: {total_cost}")

        heapq.heappush(cables, cost)
        print(f"  Купа після додавання: {cables}")

        step += 1

    print(f"Загальна мінімальна вартість: {total_cost}")

if __name__ == "__main__":
    # test_min_cable_connection_cost()
    run_task_algorithm()
