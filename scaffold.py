import argparse
from datetime import datetime
from pathlib import Path

# Nội dung mẫu mặc định cho file main.py
MAIN_TEMPLATE = """from utils.io import aoc_runner

def part1(data: str) -> int:
    # 1. IMPLEMENT LOGIC PART 1 Ở ĐÂY
    return len(data.splitlines())

def part2(data: str) -> int:
    # 2. IMPLEMENT LOGIC PART 2 Ở ĐÂY
    return len(data) * 2

@aoc_runner(submit_p1=False, submit_p2=False)
def main(): pass

if __name__ == "__main__": main()
"""

# Nội dung mẫu mặc định cho file test.py
TEST_TEMPLATE = """from utils.io import read_example
from .main import part1, part2

def test_part1():
    example_data = read_example(part=1)
    assert part1(example_data) == 3 

def test_part2():
    example_data = read_example(part=2)
    assert part2(example_data) == 34
"""


def create_scaffold():
    now = datetime.now()
    # Xác định giá trị mặc định dựa trên thời gian hiện tại
    default_year = now.year
    default_day = now.day if now.month == 12 else 1

    # 🎯 KHỞI TẠO ARGPARSE
    parser = argparse.ArgumentParser(
        description="Tự động sinh cấu trúc thư mục phẳng cho Advent of Code."
    )
    parser.add_argument(
        "-y",
        "--year",
        type=int,
        default=default_year,
        help=f"Năm cần giải (Mặc định: {default_year})",
    )
    parser.add_argument(
        "-d",
        "--day",
        type=int,
        default=default_day,
        help=f"Ngày cần giải (Mặc định: {default_day if now.month == 12 else '1 (do không phải tháng 12)'})",
    )

    args = parser.parse_args()

    # Định dạng ngày dạng chữ bắt đầu bằng "day" kèm 2 chữ số (VD: day01)
    day_str = f"day{args.day:02d}"
    target_dir = Path(str(args.year)) / day_str

    if target_dir.exists():
        print(f"⚠️ Thư mục '{target_dir}' đã tồn tại từ trước rồi!")
        return

    # Tạo cấu trúc thư mục phẳng
    target_dir.mkdir(parents=True, exist_ok=True)

    (target_dir / "__init__.py").touch()
    (target_dir / "example_p1.txt").touch()
    (target_dir / "example_p2.txt").touch()

    (target_dir / "main.py").write_text(MAIN_TEMPLATE, encoding="utf-8")
    (target_dir / "test.py").write_text(TEST_TEMPLATE, encoding="utf-8")

    print(
        f"🎉 Đã khởi tạo thành công cấu trúc cho [Năm {args.year} - Ngày {args.day}]:"
    )
    print(f"📂 {target_dir}/")
    print("├── 📄 __init__.py")
    print("├── 📄 main.py")
    print("├── 📄 test.py")
    print("├── 📄 example_p1.txt")
    print("└── 📄 example_p2.txt")


if __name__ == "__main__":
    create_scaffold()
