"""Завдання 3. Нормалізація телефонних номерів до формату SMS-розсилки."""

import re

# Український номер: «+380» і ще 9 цифр національного номера.
_UA_PHONE = re.compile(r"\+380\d{9}")


def normalize_phone(phone_number: str) -> str:
    """Повертає номер у форматі ``+380XXXXXXXXX`` або порожній рядок.

    Залишає цифри та символ «+» лише на початку. Далі додає міжнародний код:

    - номер уже починається з ``+380`` — лишається як є;
    - номер починається з ``380`` — додається лише ``+``;
    - коду немає (наприклад, ``067…`` або ``050…``) — додається ``+38``.

    Якщо рядок не є номером, який можна привести до українського формату
    ``+380`` і 9 цифр, повертає порожній рядок.
    """
    try:
        # Усе, крім цифр і «+», прибираємо (пробіли, дужки, дефіси, табуляцію).
        cleaned = re.sub(r"[^\d+]", "", phone_number)
        if not cleaned:
            return ""

        # «+» дозволений тільки попереду; плюси всередині номера відкидаємо.
        if cleaned.startswith("+"):
            digits = re.sub(r"\D", "", cleaned)
            normalized = f"+{digits}"
        else:
            digits = re.sub(r"\D", "", cleaned)
            if digits.startswith("380"):
                normalized = f"+{digits}"
            else:
                normalized = f"+38{digits}"
    except (TypeError, AttributeError, re.error):
        return ""

    if _UA_PHONE.fullmatch(normalized):
        return normalized
    return ""


def main() -> None:
    """Проганяє приклад із умови й друкує нормалізовані номери."""
    raw_numbers = [
        "067\t123 4567",
        "(095) 234-5678\n",
        "+380 44 123 4567",
        "380501234567",
        "    +38(050)123-32-34",
        "     0503451234",
        "(050)8889900",
        "38050-111-22-22",
        "38050 111 22 11   ",
    ]
    expected = [
        "+380671234567",
        "+380952345678",
        "+380441234567",
        "+380501234567",
        "+380501233234",
        "+380503451234",
        "+380508889900",
        "+380501112222",
        "+380501112211",
    ]

    sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
    print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)
    print("Збіг із очікуваним списком:", sanitized_numbers == expected)
    print("Порожній рядок для некоректного номера:", normalize_phone("не номер") == "")

    if sanitized_numbers != expected or normalize_phone("не номер") != "":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
