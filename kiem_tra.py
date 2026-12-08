
import unittest
import subprocess
import sys
import os
import time

from lo_trinh import (
    make_route,
    check_name,
    insert_stop,
    remove_stop,
    reverse_range,
    reverse_route,
    rotate_route
)


class TestAhamoveRoute(unittest.TestCase):

    def test_make_route(self):
        route = make_route()

        self.assertEqual(len(route), 5)
        self.assertEqual(route[0], "Kho Quận 1")
        self.assertEqual(route[4], "Thảo Điền")

        self.assertTrue(check_name("Vincom"))
        self.assertFalse(check_name(""))
        self.assertFalse(check_name("   "))

    def test_insert_stop(self):
        route = make_route()

        success, shifts = insert_stop(route, 1, "Bưu điện")

        self.assertTrue(success)
        self.assertEqual(shifts, 5)
        self.assertEqual(route[0], "Bưu điện")

        route = make_route()

        success, shifts = insert_stop(route, 6, "Sân bay")

        self.assertTrue(success)
        self.assertEqual(shifts, 0)
        self.assertEqual(route[-1], "Sân bay")

        old_route = make_route()

        success, shifts = insert_stop(old_route, 9, "Điểm sai")

        self.assertFalse(success)
        self.assertEqual(old_route, make_route())

        success, shifts = insert_stop(old_route, 2, "   ")

        self.assertFalse(success)

    def test_remove_stop(self):
        route = make_route()

        success, name, shifts = remove_stop(route, 1)

        self.assertTrue(success)
        self.assertEqual(name, "Kho Quận 1")
        self.assertEqual(shifts, 4)

        route = make_route()

        success, name, shifts = remove_stop(route, 5)

        self.assertTrue(success)
        self.assertEqual(name, "Thảo Điền")
        self.assertEqual(shifts, 0)

        route = []

        success, name, shifts = remove_stop(route, 1)

        self.assertFalse(success)
        self.assertEqual(route, [])

    def test_reverse_route(self):
        route = ["A", "B", "C", "D", "E"]

        swaps = reverse_range(route, 1, 3)

        self.assertEqual(route, ["A", "D", "C", "B", "E"])
        self.assertEqual(swaps, 1)

        route = ["A", "B", "C", "D", "E"]

        swaps = reverse_route(route)

        self.assertEqual(route, ["E", "D", "C", "B", "A"])
        self.assertEqual(swaps, 2)

        route = ["A"]

        swaps = reverse_route(route)

        self.assertEqual(route, ["A"])
        self.assertEqual(swaps, 0)

    def test_rotate_route(self):
        route = ["A", "B", "C", "D", "E"]

        success, swaps = rotate_route(route, 3)

        self.assertTrue(success)
        self.assertEqual(route, ["C", "D", "E", "A", "B"])
        self.assertEqual(swaps, 4)

        route = ["A", "B", "C", "D", "E"]

        success, swaps = rotate_route(route, 1)

        self.assertTrue(success)
        self.assertEqual(route, ["A", "B", "C", "D", "E"])
        self.assertEqual(swaps, 0)

        route = ["A", "B", "C", "D", "E"]

        success, swaps = rotate_route(route, 5)

        self.assertTrue(success)
        self.assertEqual(route, ["E", "A", "B", "C", "D"])

        route = ["A", "B", "C"]

        success, swaps = rotate_route(route, 0)

        self.assertFalse(success)
        self.assertEqual(route, ["A", "B", "C"])

        route = list(range(200000))

        start_time = time.time()
        success, swaps = rotate_route(route, 100000)
        elapsed = time.time() - start_time

        self.assertTrue(success)
        self.assertEqual(route[0], 99999)
        self.assertEqual(route[-1], 99998)

        print(f"\nThời gian xoay 200.000 điểm: {elapsed:.4f} giây")

        self.assertLess(elapsed, 2)

    def test_main_cli(self):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        main_path = os.path.join(base_dir, "main.py")

        user_input = "\n".join([
            "1",
            "2",
            "2",
            "Vincom Đồng Khởi",
            "2",
            "9",
            "X",
            "2",
            "abc",
            "2",
            "3",
            "   ",
            "3",
            "1",
            "4",
            "1",
            "4",
            "2",
            "3",
            "9",
            "4",
            "9",
            "0",
            "3",
            "1",
            "5"
        ]) + "\n"

        result = subprocess.run(
            [sys.executable, main_path],
            input=user_input,
            capture_output=True,
            text=True,
            timeout=10
        )

        output = result.stdout

        self.assertEqual(result.returncode, 0)

        self.assertIn(
            "Đã chèn vào vị trí 2 (dịch 4 điểm).",
            output
        )

        self.assertIn(
            "Lỗi: Vị trí phải từ 1 đến 7",
            output
        )

        self.assertIn(
            "Lỗi: Vị trí phải là số nguyên.",
            output
        )

        self.assertIn(
            "Lỗi: Tên điểm dừng không được để trống.",
            output
        )

        self.assertIn(
            "Đã xóa Kho Quận 1 (dịch 5 điểm).",
            output
        )

        self.assertIn("Đã đảo ngược lộ trình", output)
        self.assertIn("Đã xoay lộ trình từ điểm 3", output)

        self.assertIn(
            "Lỗi: Chức năng không hợp lệ.",
            output
        )

        self.assertIn(
            "Lỗi: Vui lòng chọn chức năng từ 1 đến 5.",
            output
        )

        self.assertIn("Đã thoát chương trình.", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
