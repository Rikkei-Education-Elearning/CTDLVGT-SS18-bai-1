"""Các phép xử lý danh mục Nguyễn Kim; không đọc/ghi terminal ở đây."""
from bisect import bisect_left, bisect_right
import re

MAX_PRICE = 200_000_000


def check_price(value):
    """Đổi giá nhập thành số nguyên; ném ValueError nếu sai định dạng/phạm vi."""
    if isinstance(value, bool):
        raise ValueError("Giá phải là số nguyên từ 0 đến 200000000")
    if isinstance(value, int):
        price = value
    elif isinstance(value, str) and re.fullmatch(r"(?:\d+|\d{1,3}(?:\.\d{3})+)", value.strip()):
        price = int(value.strip().replace(".", ""))
    else:
        raise ValueError("Giá phải là số nguyên từ 0 đến 200000000")
    if not 0 <= price <= MAX_PRICE:
        raise ValueError("Giá phải là số nguyên từ 0 đến 200000000")
    return price


def format_price(price):
    """Định dạng giá theo quy ước dấu chấm hàng nghìn."""
    return f"{price:,}".replace(",", ".") + "đ"


def make_catalog():
    """Tạo danh mục mẫu đã xếp theo (giá, mã)."""
    return sorted([
        (2_490_000, "NK1007", "Nồi chiên không dầu"),
        (3_990_000, "NK1002", "Máy lọc không khí"),
        (3_990_000, "NK1005", "Lò vi sóng"),
        (6_490_000, "NK1001", "Máy giặt 8kg"),
        (8_990_000, "NK1004", "Tủ lạnh 300L"),
        (8_990_000, "NK1008", "Điều hòa 1HP"),
        (12_990_000, "NK1003", "Tivi 55 inch"),
        (24_990_000, "NK1006", "Laptop văn phòng"),
    ])


def filter_range(catalog, lower, upper):
    """Lọc hai đầu bao gồm; dùng lát cắt và hai mốc tìm nhị phân."""
    lower, upper = check_price(lower), check_price(upper)
    if lower > upper:
        raise ValueError(f"Khoảng giá không hợp lệ: {format_price(lower)} - {format_price(upper)}")
    return catalog[bisect_left(catalog, (lower,)):bisect_left(catalog, (upper + 1,))]


def filter_below(catalog, price):
    """Lấy sản phẩm có giá nhỏ hơn hẳn mốc."""
    price = check_price(price)
    return catalog[:bisect_left(catalog, (price,))]


def filter_at_least(catalog, price):
    """Lấy sản phẩm có giá bằng hoặc lớn hơn mốc."""
    price = check_price(price)
    return catalog[bisect_left(catalog, (price,)):]


def suggest_by_budget(catalog, budget):
    """Trả về (đắt nhất vừa túi tiền, rẻ nhất vượt ngân sách)."""
    budget = check_price(budget)
    split = bisect_left(catalog, (budget + 1,))
    return (catalog[split - 1] if split else None,
            catalog[split] if split < len(catalog) else None)


def add_product(catalog, price, code, name):
    """Xác thực và chèn sản phẩm theo (giá, mã); trả về vị trí tính từ 1."""
    price = check_price(price)
    if not isinstance(code, str) or not re.fullmatch(r"NK\d{4}", code):
        raise ValueError("Mã sản phẩm phải có dạng NK và 4 chữ số")
    if any(item[1] == code for item in catalog):
        raise ValueError(f"Mã sản phẩm đã có: {code}")
    if not isinstance(name, str) or not 1 <= len(name.strip()) <= 40:
        raise ValueError("Tên sản phẩm phải có từ 1 đến 40 ký tự")
    position = bisect_right(catalog, (price, code, ""))
    catalog.insert(position, (price, code, name.strip()))
    return position + 1
