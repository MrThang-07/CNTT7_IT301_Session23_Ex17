"""Đo thời gian thật của ba cách tìm mã lặp và đối chiếu với số bước."""

import platform
import random
import timeit

from dem_buoc import dup_pairs, dup_set, dup_sorted, step_ratios, steps_table

SIZES = [1000, 2000, 4000, 8000]
REPEAT = 7


def best_time(task):
    """Thời gian nhỏ nhất (giây) của một lần chạy task."""
    timer = timeit.Timer(task)
    number, _ = timer.autorange()
    return min(timer.repeat(repeat=REPEAT, number=number)) / number


def count_sort_comparisons(codes):
    """Số phép so sánh mà sorted thực hiện khi xếp codes."""
    count = 0

    class Counted:
        def __init__(self, value):
            self.value = value

        def __lt__(self, other):
            nonlocal count
            count += 1
            return self.value < other.value

    sorted(Counted(code) for code in codes)
    return count


def main():
    print("Python", platform.python_version(), "|", platform.platform())
    for func in (dup_pairs, dup_sorted, dup_set):
        rows = steps_table(func, SIZES)
        times = []
        for n in SIZES:
            data = list(range(n))  # tạo dữ liệu ngoài phần bấm giờ
            times.append(best_time(lambda: func(data)))
        print(f"\n{func.__name__}")
        print("  số bước      :", [steps for _, steps in rows])
        print("  thời gian, ms:", [round(t * 1000, 4) for t in times])
        print("  tỉ lệ bước   :", [round(r, 2) for r in step_ratios(rows)])
        print("  tỉ lệ giờ    :", [round(b / a, 2) for a, b in zip(times, times[1:])])

    ordered = list(range(8000))
    shuffled = ordered[:]
    random.Random(1).shuffle(shuffled)
    print("\nRiêng sorted, n = 8000")
    for label, data in (("đã xếp", ordered), ("xáo trộn", shuffled)):
        print(f"  {label}: {best_time(lambda: sorted(data)) * 1000:.4f} ms, "
              f"{count_sort_comparisons(data)} phép so")

    print("\nĐếm cả phép so khi xếp (danh mục xáo trộn)")
    totals = []
    for n in SIZES:
        data = list(range(n))
        random.Random(1).shuffle(data)
        totals.append((n, count_sort_comparisons(data) + dup_sorted(data)[1]))
    print("  tổng bước:", [steps for _, steps in totals])
    print("  tỉ lệ    :", [round(r, 2) for r in step_ratios(totals)])


if __name__ == "__main__":
    main()
