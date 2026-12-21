"""Учебный модуль ЛР №6 для демонстрации CI."""


def multiply(a, b):
    """Вернуть произведение двух чисел."""
    return a * b


def is_positive(number):
    """Проверить, является ли число положительным."""
    return number > 0


if __name__ == "__main__":
    print("3 * 4 =", multiply(3, 4))
    print("5 положительное:", is_positive(5))
