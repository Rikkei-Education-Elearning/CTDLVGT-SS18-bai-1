"""CLI lọc danh mục sản phẩm Nguyễn Kim."""
from loc_gia import (add_product, check_price, filter_at_least, filter_below,
                     filter_range, format_price, make_catalog, suggest_by_budget)


def show_products(products):
    """In danh sách cùng số lượng theo định dạng đề bài."""
    for index, (price, code, name) in enumerate(products, 1):
        print(f"{index}. {code} | {name} | {format_price(price)}")
    print(f"Có {len(products)} sản phẩm")


def main():
    catalog = make_catalog()
    while True:
        print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
        print("1. Xem danh mục\n2. Lọc theo giá\n3. Gợi ý theo ngân sách\n4. Thêm sản phẩm\n5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_products(catalog)
        elif choice == "2":
            print("1. Trong khoảng giá\n2. Dưới mức giá\n3. Từ mức giá trở lên\n4. Quay lại")
            mode = input("Chọn cách lọc (1-4): ").strip()
            try:
                if mode == "1":
                    lower = check_price(input("Giá từ: "))
                    upper = check_price(input("Giá đến: "))
                    show_products(filter_range(catalog, lower, upper))
                elif mode == "2":
                    show_products(filter_below(catalog, input("Giá: ")))
                elif mode == "3":
                    show_products(filter_at_least(catalog, input("Giá: ")))
                elif mode != "4":
                    raise ValueError("Lựa chọn lọc phải từ 1 đến 4")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                budget = check_price(input("Ngân sách: "))
                within, over = suggest_by_budget(catalog, budget)
                print("Vừa túi tiền nhất: " + (f"{within[1]} | {within[2]} | {format_price(within[0])}" if within else "không có"))
                print("Rẻ nhất vượt ngân sách: " + (f"{over[1]} | {over[2]} | {format_price(over[0])}" if over else "không có"))
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                price = input("Giá: ")
                code = input("Mã sản phẩm: ").strip()
                name = input("Tên sản phẩm: ")
                position = add_product(catalog, price, code, name)
                print(f"Đã thêm {code} ở vị trí {position}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            return
        else:
            print("Lỗi: Lựa chọn chức năng phải từ 1 đến 5")


if __name__ == "__main__":
    main()
