"""Завдання 2. Унікальні номери для лотерейного квитка."""

import random


def _is_int(value: object) -> bool:
    """Перевіряє, що значення є цілим числом, але не bool."""
    return isinstance(value, int) and not isinstance(value, bool)


def get_ticket_numbers(min_num: int, max_num: int, quantity: int) -> list[int]:
    """Повертає відсортований список унікальних випадкових чисел.

    Числа вибираються з діапазону ``min_num`` … ``max_num`` включно.
    ``quantity`` — скільки чисел потрібно взяти.

    Обмеження:
    - ``min_num`` не менше за 1;
    - ``max_num`` не більше за 1000;
    - ``min_num`` не більше за ``max_num``;
    - ``quantity`` від 1 до кількості чисел у діапазоні;
    - усі параметри — цілі числа.

    Якщо параметри некоректні або виходять за ці межі, повертає порожній список.
    Унікальність гарантує ``random.sample``.
    """
    if not (_is_int(min_num) and _is_int(max_num) and _is_int(quantity)):
        return []
    if min_num < 1 or max_num > 1000 or min_num > max_num:
        return []

    available = max_num - min_num + 1
    if quantity < 1 or quantity > available:
        return []

    # random.sample сам не повторює значення; далі впорядковуємо їх.
    return sorted(random.sample(range(min_num, max_num + 1), quantity))


def main() -> None:
    """Показує приклад лотереї 6 із 49 і кілька некоректних викликів."""
    numbers = get_ticket_numbers(1, 49, 6)
    print("Ваші лотерейні числа:", numbers)

    example_ok = (
        len(numbers) == 6
        and numbers == sorted(set(numbers))
        and all(1 <= number <= 49 for number in numbers)
    )
    print("Приклад коректний (6 унікальних відсортованих чисел від 1 до 49):", example_ok)

    invalid_calls = (
        (0, 49, 6),
        (1, 1001, 6),
        (1, 49, 0),
        (1, 49, 50),
        (10, 5, 3),
    )
    invalid_ok = all(get_ticket_numbers(*args) == [] for args in invalid_calls)
    print("Некоректні параметри повертають []:", invalid_ok)

    if not example_ok or not invalid_ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
