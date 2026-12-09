from datetime import date
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]


def get_day_dir(year: int | None = None, day: int | None = None) -> Path:
    today = date.today()

    year = year or today.year
    day = day or min(today.day, 25)

    if not 2015 <= year <= today.year:
        raise ValueError(f"Year must be between 2015 and {today.year}.")

    if not 1 <= day <= 25:
        raise ValueError("Day must be between 1 and 25.")

    return ROOT_DIR / f"y{year}" / f"d{day:02d}"
