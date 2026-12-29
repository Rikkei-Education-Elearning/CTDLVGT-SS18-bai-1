"""Bốn nhóm kiểm tra nghiệp vụ, ràng buộc và luồng CLI của bài 1."""
import inspect
import subprocess
import sys
from pathlib import Path

from loc_gia import (add_product, filter_at_least, filter_below, filter_range,
                     make_catalog, suggest_by_budget)


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def main():
    catalog = make_catalog()
    # Mục 1: dữ liệu mẫu và các truy vấn thông thường.
    check(len(catalog) == 8, "catalog mẫu phải có 8 sản phẩm")
    check(len(filter_range(catalog, 3_990_000, 8_990_000)) == 5, "lọc khoảng gồm hai đầu")
    check(len(filter_below(catalog, 3_990_000)) == 1, "lọc dưới mốc")
    check(len(filter_at_least(catalog, 8_990_000)) == 4, "lọc từ mốc")
    print("Mục 1: danh mục và truy vấn cơ bản đạt")

    # Mục 2: biên, khoảng rỗng, ngân sách và chèn cùng giá.
    check(filter_range(catalog, 30_000_000, 40_000_000) == [], "khoảng rỗng")
    try:
        filter_range(catalog, 9_000_000, 3_000_000)
    except ValueError:
        pass
    else:
        raise AssertionError("khoảng ngược phải lỗi")
    check(suggest_by_budget(catalog, 1)[0] is None, "ngân sách thấp")
    position = add_product(catalog, 3_990_000, "NK1009", "Sản phẩm thêm")
    check(position == 4 and catalog[3][1] == "NK1009", "chèn sau nhóm giá theo mã")
    print("Mục 2: edge cases đạt")

    # Mục 3: hai hàm truy vấn không có vòng lặp tường minh.
    for function in (filter_range, filter_below, filter_at_least, suggest_by_budget):
        source = inspect.getsource(function)
        check("for " not in source and "while " not in source, f"{function.__name__} có vòng lặp")
    print("Mục 3: ràng buộc bisect/lát cắt đạt")

    # Mục 4: chạy CLI với dữ liệu sai và xác nhận thông báo theo đề.
    inputs = "2\n1\n9000000\n3000000\n4\n2.490.000\nNK1007\nTrùng mã\n5\n"
    result = subprocess.run([sys.executable, "-X", "utf8", str(Path(__file__).with_name("main.py"))],
                            input=inputs, text=True, encoding="utf-8", capture_output=True, timeout=5)
    check(result.returncode == 0, result.stderr)
    check("Khoảng giá không hợp lệ: 9.000.000đ - 3.000.000đ" in result.stdout, "thiếu lỗi khoảng")
    check("Mã sản phẩm đã có: NK1007" in result.stdout, "thiếu lỗi mã trùng")
    print("Mục 4: menu CLI đạt")


if __name__ == "__main__":
    main()
