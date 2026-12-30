import os
import subprocess
import sys
from pathlib import Path


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    """Запускает CLI как модуль deadline_calc.cli с указанными аргументами."""
    repo_root = Path(__file__).resolve().parents[1]
    src_path = repo_root / "src"
    env = os.environ.copy()
    existing_pythonpath = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = (
        str(src_path)
        if not existing_pythonpath
        else str(src_path) + os.pathsep + existing_pythonpath
    )
    return subprocess.run(
        [sys.executable, "-m", "deadline_calc.cli", *args],
        capture_output=True,
        text=True,
        env=env,
    )


def test_cli_success_prints_daily_norm_and_exits_zero():
    """Штатный запуск: выводит дневную норму и завершается с кодом 0."""
    result = run_cli("--remaining", "10", "--days-left", "5")

    assert result.returncode == 0
    assert result.stdout.strip() == "2"
    assert result.stderr == ""


def test_cli_invalid_values_returns_nonzero_and_stderr_message():
    """Некорректные значения (days_left=0): ненулевой код и сообщение в stderr."""
    result = run_cli("--remaining", "10", "--days-left", "0")

    assert result.returncode != 0
    assert result.stdout == ""
    assert result.stderr.strip() != ""
    assert "days_left" in result.stderr or "error" in result.stderr.lower()


def test_cli_invalid_input_returns_nonzero_and_stderr_message():
    """Неверный ввод (не число): ненулевой код и сообщение об ошибке в stderr."""
    result = run_cli("--remaining", "abc", "--days-left", "5")

    assert result.returncode != 0
    assert result.stdout == ""
    assert result.stderr.strip() != ""
    assert "error" in result.stderr.lower() or "invalid" in result.stderr.lower()
