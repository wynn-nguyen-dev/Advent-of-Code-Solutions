import inspect
import os
import sys
from pathlib import Path
from typing import Any

import pytest
import requests
from dotenv import load_dotenv

load_dotenv()
AOC_SESSION = os.getenv("AOC_SESSION")


class AoCStructureError(Exception):
    """Exception bắn ra khi cấu trúc thư mục hoặc file không đúng quy ước."""


def _get_year_day_folder(func) -> tuple[int, int, Path]:
    module_file = sys.modules[func.__module__].__file__
    if module_file is None:
        raise AoCStructureError("Không thể xác định đường dẫn file nguồn.")

    file_path = Path(module_file)
    folder = file_path.parent

    try:
        day_digits = "".join(filter(str.isdigit, folder.name))
        day = int(day_digits)
        year = int(folder.parent.name)
    except ValueError:
        raise AoCStructureError(
            f"Cấu trúc thư mục '{folder.name}' không đúng quy ước.\n"
            "Tên thư mục năm phải là số (VD: 2026) và thư mục ngày phải chứa số (VD: day01)."
        )
    return year, day, folder


def read_example(part: int) -> str:
    """Đọc file ví dụ mẫu. Nếu file chưa có hoặc rỗng, tự động SKIP bài test đó."""
    caller_frame = inspect.stack()[1]
    caller_file = Path(caller_frame.filename)
    folder = caller_file.parent

    path = folder / f"example_p{part}.txt"
    if not path.exists() and part == 2:
        path = folder / "example_p1.txt"

    # 🎯 TỰ ĐỘNG SKIP TEST: Nếu không tìm thấy file hoặc file hoàn toàn trống
    if not path.exists() or path.read_text().strip() == "":
        pytest.skip(
            f"Chưa có dữ liệu mẫu cho Part {part} (File trống hoặc chưa tạo). Tự động bỏ qua."
        )

    return path.read_text().strip()


def _get_input(year: int, day: int, part: int, folder: Path) -> str:
    """Đọc file input_p1.txt hoặc input_p2.txt. Nếu không có session, dùng file local."""
    input_file = folder / f"input_p{part}.txt"

    if part == 2 and not input_file.exists():
        p1_file = folder / "input_p1.txt"
        if p1_file.exists():
            input_file.write_text(p1_file.read_text())

    if not input_file.exists():
        # 🎯 KIỂM TRA SESSION: Nếu chưa điền cấu hình COOKIE
        if not AOC_SESSION:
            raise AoCStructureError(
                f"❌ Thiếu file 'input_p{part}.txt' ở local và không tìm thấy AOC_SESSION trong file .env để tải tự động.\n"
                f"Vui lòng tạo thủ công file '{input_file.name}' hoặc bổ sung cấu hình AOC_SESSION."
            )

        print(f"📥 Tự động tải input thật cho Năm {year} Ngày {day} (Part {part})...")
        url = f"https://adventofcode.com{year}/day/{day}/input"
        headers = {"Cookie": f"session={AOC_SESSION}", "User-Agent": "://github.com"}
        res = requests.get(url, headers=headers)
        if res.status_code == 200:
            input_file.write_text(res.text)
        else:
            raise Exception(
                f"Lỗi tải input từ AoC: {res.status_code}. Kiểm tra lại mã AOC_SESSION."
            )

    return input_file.read_text().strip()


def _submit(year: int, day: int, part: int, answer: Any):
    """Gửi đáp án tự động. Nếu không có session, bỏ qua không submit."""
    # 🎯 BỎ QUA SUBMIT: Nếu không có mã session cookie
    if not AOC_SESSION:
        print(
            f"⚠️ Không có AOC_SESSION trong file .env. Bỏ qua bước tự động nộp đáp án Part {part}."
        )
        return

    print(f"🚀 Đang nộp đáp án Part {part}: {answer}...")
    url = f"https://adventofcode.com{year}/day/{day}/answer"
    headers = {"Cookie": f"session={AOC_SESSION}", "User-Agent": "://github.com"}
    res = requests.post(
        url, headers=headers, data={"level": str(part), "answer": str(answer)}
    )
    if "That's the right answer" in res.text:
        print("✅ ĐÁP ÁN ĐÚNG! Bạn nhận được 🌟")
    elif "Did you already solve it" in res.text:
        print("⚠️ Bài này bạn đã giải trước đó rồi.")
    elif "That's not the right answer" in res.text:
        print("❌ Sai rồi! Kiểm tra lại thuật toán nhé.")
    else:
        print("ℹ️ Kết quả khác (cooldown):", res.text[:150])


def aoc_runner(submit_p1: bool = False, submit_p2: bool = False):
    def decorator(func_main):
        def wrapper():
            year, day, folder = _get_year_day_folder(func_main)

            module = sys.modules[func_main.__module__]
            part1_func = getattr(module, "part1", None)
            part2_func = getattr(module, "part2", None)

            if part1_func:
                try:
                    real_input_p1 = _get_input(year, day, 1, folder)
                    ans1 = part1_func(real_input_p1)
                    print(f"⭐ [Năm {year} Ngày {day}] Part 1 Result: {ans1}")
                    if submit_p1 and ans1 is not None:
                        _submit(year, day, 1, ans1)
                except AoCStructureError as e:
                    print(e)

            print("-" * 35)

            if part2_func:
                try:
                    real_input_p2 = _get_input(year, day, 2, folder)
                    ans2 = part2_func(real_input_p2)
                    print(f"⭐⭐ [Năm {year} Ngày {day}] Part 2 Result: {ans2}")
                    if submit_p2 and ans2 is not None:
                        _submit(year, day, 2, ans2)
                except AoCStructureError as e:
                    print(e)

        return wrapper

    return decorator
