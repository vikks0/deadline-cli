import pytest

from deadline_calc.calc import daily_plan


def test_daily_plan_zero_remaining_positive_days():
    """Ноль задач при наличии дней: норма равна 0."""
    assert daily_plan(0, 5) == 0


def test_daily_plan_even_division():
    """Обычный случай: объём делится на дни поровну."""
    assert daily_plan(10, 5) == 2


def test_daily_plan_deadline_today_raises():
    """Дедлайн сегодня (0 дней): нельзя планировать на ноль дней."""
    with pytest.raises(ValueError):
        daily_plan(10, 0)


def test_daily_plan_zero_remaining_deadline_today_raises():
    """Ноль задач и 0 дней: единое правило валидации days_left <= 0."""
    with pytest.raises(ValueError):
        daily_plan(0, 0)


def test_daily_plan_overdue_negative_days_raises():
    """Просроченный дедлайн (отрицательные дни) — некорректный ввод."""
    with pytest.raises(ValueError):
        daily_plan(10, -1)


def test_daily_plan_negative_remaining_raises():
    """Отрицательный объём работы — некорректный ввод."""
    with pytest.raises(ValueError):
        daily_plan(-5, 3)


def test_daily_plan_both_negative_raises():
    """Оба параметра некорректны: функция должна отклонять ввод."""
    with pytest.raises(ValueError):
        daily_plan(-1, -1)


def test_daily_plan_invalid_type_raises():
    """Некорректный тип ввода должен вызывать явную ошибку."""
    with pytest.raises(TypeError):
        daily_plan("10", 2)
