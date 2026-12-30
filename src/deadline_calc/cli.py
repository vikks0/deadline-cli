from __future__ import annotations

import argparse
import sys

from deadline_calc.calc import daily_plan


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="deadline_calc",
        description="Рассчитать рекомендуемый дневной объём задач/страниц до дедлайна.",
    )
    parser.add_argument(
        "--remaining",
        type=int,
        required=True,
        help="Сколько задач/страниц осталось (целое число >= 0).",
    )
    parser.add_argument(
        "--days-left",
        type=int,
        required=True,
        help="Сколько дней осталось до дедлайна (целое число > 0).",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        result = daily_plan(args.remaining, args.days_left)
    except (ValueError, TypeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
