
def make_route():
    return [
        "Kho Quận 1",
        "Chợ Bến Thành",
        "Nhà thờ Đức Bà",
        "Landmark 81",
        "Thảo Điền"
    ]


def check_name(name):
    return isinstance(name, str) and name.strip() != ""


def insert_stop(route, position, name):
    n = len(route)

    if not isinstance(position, int) or isinstance(position, bool):
        return False, 0

    if position < 1 or position > n + 1:
        return False, 0

    if not check_name(name):
        return False, 0

    index = position - 1
    route.append("")

    shifts = 0

    for i in range(n, index, -1):
        route[i] = route[i - 1]
        shifts += 1

    route[index] = name.strip()

    return True, shifts


def remove_stop(route, position):
    n = len(route)

    if n == 0:
        return False, "", 0

    if not isinstance(position, int) or isinstance(position, bool):
        return False, "", 0

    if position < 1 or position > n:
        return False, "", 0

    index = position - 1
    removed_name = route[index]

    shifts = 0

    for i in range(index, n - 1):
        route[i] = route[i + 1]
        shifts += 1

    del route[-1]

    return True, removed_name, shifts


def reverse_range(route, left, right):
    swaps = 0

    while left < right:
        route[left], route[right] = route[right], route[left]

        left += 1
        right -= 1
        swaps += 1

    return swaps


def reverse_route(route):
    n = len(route)

    if n <= 1:
        return 0

    return reverse_range(route, 0, n - 1)


def rotate_route(route, k):
    n = len(route)

    if not isinstance(k, int) or isinstance(k, bool):
        return False, 0

    if n == 0 or k < 1 or k > n:
        return False, 0

    if k == 1:
        return True, 0

    swaps = reverse_range(route, 0, k - 2)
    swaps += reverse_range(route, k - 1, n - 1)
    swaps += reverse_range(route, 0, n - 1)

    return True, swaps
