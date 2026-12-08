
from lo_trinh import (
    make_route,
    check_name,
    insert_stop,
    remove_stop,
    reverse_route,
    rotate_route
)


def show_route(route):
    if len(route) == 0:
        print("Lộ trình hiện tại đang trống.")
        return

    result = []

    for i in range(len(route)):
        result.append(f"{i + 1}. {route[i]}")

    print(" -> ".join(result))


def read_integer(message):
    value = input(message).strip()

    try:
        return int(value)
    except ValueError:
        return None


def main():
    route = make_route()

    while True:
        print("\n===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
        print("1. Xem lộ trình")
        print("2. Chèn điểm dừng")
        print("3. Xóa điểm dừng")
        print("4. Sắp lại lộ trình")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_route(route)

        elif choice == "2":
            position = read_integer("Vị trí chèn: ")

            if position is None:
                print("Lỗi: Vị trí phải là số nguyên.")
                continue

            name = input("Tên điểm dừng: ")

            if not check_name(name):
                print("Lỗi: Tên điểm dừng không được để trống.")
                continue

            success, shifts = insert_stop(route, position, name)

            if success:
                print(
                    f"Đã chèn vào vị trí {position} "
                    f"(dịch {shifts} điểm)."
                )
            else:
                print(
                    f"Lỗi: Vị trí phải từ 1 đến {len(route) + 1}"
                )

        elif choice == "3":
            if len(route) == 0:
                print("Lỗi: Lộ trình đang trống.")
                continue

            position = read_integer("Vị trí xóa: ")

            if position is None:
                print("Lỗi: Vị trí phải là số nguyên.")
                continue

            success, name, shifts = remove_stop(route, position)

            if success:
                print(
                    f"Đã xóa {name} "
                    f"(dịch {shifts} điểm)."
                )
            else:
                print(
                    f"Lỗi: Vị trí phải từ 1 đến {len(route)}"
                )

        elif choice == "4":
            print("\n===== SẮP LẠI LỘ TRÌNH =====")
            print("1. Đảo ngược lộ trình")
            print("2. Bắt đầu từ điểm thứ k")

            sub_choice = input("Chọn chức năng (1-2): ").strip()

            if sub_choice == "1":
                swaps = reverse_route(route)

                print(
                    f"Đã đảo ngược lộ trình "
                    f"(đổi chỗ {swaps} lần)."
                )

            elif sub_choice == "2":
                if len(route) == 0:
                    print("Lỗi: Lộ trình đang trống.")
                    continue

                k = read_integer("Bắt đầu từ điểm thứ k: ")

                if k is None:
                    print("Lỗi: k phải là số nguyên.")
                    continue

                success, swaps = rotate_route(route, k)

                if success:
                    print(
                        f"Đã xoay lộ trình từ điểm {k} "
                        f"(đổi chỗ {swaps} lần)."
                    )
                else:
                    print(
                        f"Lỗi: k phải từ 1 đến {len(route)}"
                    )

            else:
                print("Lỗi: Chức năng không hợp lệ.")

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5.")


if __name__ == "__main__":
    main()
