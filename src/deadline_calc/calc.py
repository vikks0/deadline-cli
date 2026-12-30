def daily_plan(remaining: int, days_left: int) -> int:
    """Возвращает дневную норму задач/страниц.

    Валидация:
    - remaining и days_left должны быть int (bool не допускается).
    - remaining не может быть отрицательным.
    - days_left должен быть > 0.
    """
    if isinstance(remaining, bool) or not isinstance(remaining, int):
        raise TypeError("remaining must be an int")
    if isinstance(days_left, bool) or not isinstance(days_left, int):
        raise TypeError("days_left must be an int")
    if remaining < 0:
        raise ValueError("remaining cannot be negative")
    if days_left <= 0:
        raise ValueError("days_left must be > 0")

    return remaining // days_left
