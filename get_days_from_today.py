"""Завдання 1. Кількість днів від заданої дати до сьогоднішньої."""

from datetime import datetime


def get_days_from_today(date_str: str) -> int | None:
    """Повертає кількість днів від дати `date_str` до сьогодні.

    Дата передається рядком у форматі ``YYYY-MM-DD`` (наприклад, ``2020-10-09``).
    Рахуються лише календарні дні: час доби ігнорується. Якщо задана дата
    пізніша за сьогодні, результат від'ємний.

    Некоректний формат або неіснуюча дата не призводять до аварійного
    завершення: функція повертає ``None``.
    """
    try:
        given_date = datetime.strptime(date_str.strip(), "%Y-%m-%d").date()
    except (ValueError, AttributeError, TypeError):
        return None

    # datetime.today() містить час, тому беремо лише дату.
    today = datetime.today().date()
    return (today - given_date).days


def main() -> None:
    """Запускає приклад із умови та звіряє його з поточною датою."""
    sample = "2021-10-09"
    result = get_days_from_today(sample)
    expected = (datetime.today().date() - datetime(2021, 10, 9).date()).days
    # Контрольний приклад умови: 5 травня 2021 відносно 9 жовтня 2021.
    reference = (datetime(2021, 5, 5).date() - datetime(2021, 10, 9).date()).days

    print(f"get_days_from_today({sample!r}) = {result}")
    print(f"Очікувана різниця від сьогодні ({datetime.today().date()}): {expected}")
    print(f"Збіг із поточною датою: {result == expected}")
    print(f"Якщо сьогодні 2021-05-05, результат для {sample!r}: {reference}")
    print(f"Некоректний формат '09-10-2021': {get_days_from_today('09-10-2021')!r}")

    if result != expected or reference != -157:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
