"""Đếm bước của ba cách tìm mã vạch lặp trên KiotViet, đọc tỉ lệ khi n gấp đôi."""


def dup_pairs(codes):
    """So từng cặp: trả (có mã lặp hay không, số phép so hai mã đã thực hiện); dừng ở cặp lặp đầu tiên."""
    steps = 0
    for i in range(len(codes)):
        for j in range(i + 1, len(codes)):
            steps += 1
            if codes[i] == codes[j]:
                return True, steps
    return False, steps


def dup_sorted(codes):
    """Xếp một bản sao rồi so các cặp kề nhau: trả (có lặp, số phép so cặp kề); không đếm bước của việc xếp."""
    ordered = sorted(codes)  # bản sao, không sửa danh mục
    steps = 0
    for i in range(1, len(ordered)):
        steps += 1
        if ordered[i - 1] == ordered[i]:
            return True, steps
    return False, steps


def dup_set(codes):
    """Ghi nhớ bằng tập hợp: trả (có lặp, số lần tra tập hợp); dừng ở mã lặp đầu tiên."""
    seen = set()
    steps = 0
    for code in codes:
        steps += 1
        if code in seen:
            return True, steps
        seen.add(code)
    return False, steps


def steps_table(func, sizes):
    """Bảng (n, số bước) của func trên trường hợp xấu nhất list(range(n))."""
    return [(n, func(list(range(n)))[1]) for n in sizes]


def step_ratios(rows):
    """Tỉ lệ số bước của mỗi dòng so với dòng ngay trước; dòng trước có 0 bước thì bỏ qua tỉ lệ đó."""
    return [steps / previous for (_, previous), (_, steps) in zip(rows, rows[1:]) if previous != 0]


def guess(ratio):
    """Độ phức tạp phù hợp với tỉ lệ khi n gấp đôi."""
    if ratio < 1.5:
        return "O(1) hoặc O(log n)"
    if ratio < 3:
        return "O(n) hoặc O(n log n)"
    return "O(n²)"


def verdict(name, func, sizes):
    """Dòng nhận định: số bước ở từng kích thước, tỉ lệ cuối (2 chữ số thập phân) và độ phức tạp theo tỉ lệ cuối."""
    rows = steps_table(func, sizes)
    counts = ", ".join(str(steps) for _, steps in rows)
    ratios = step_ratios(rows)
    if not ratios:
        return f"{name}: {counts} bước → chưa đủ số liệu"
    return f"{name}: {counts} bước → tỉ lệ cuối {ratios[-1]:.2f} → {guess(ratios[-1])}"


if __name__ == "__main__":
    print(dup_pairs(["A1", "B2", "A1", "C3"]), dup_sorted(["A1", "B2", "A1", "C3"]), dup_set(["A1", "B2", "A1", "C3"]))
    sizes = [1000, 2000, 4000, 8000]
    for name, func in [("so từng cặp", dup_pairs), ("xếp rồi so kề", dup_sorted), ("tập hợp", dup_set)]:
        print(verdict(name, func, sizes))
