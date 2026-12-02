"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""


from functools import lru_cache


def choose_count_v1(n, k):
    """Số cách chọn k ô khác nhau trong n ô (không kể thứ tự); k < 0 hoặc k > n thì 0."""
    # Ý tưởng: xét ô cuối; chọn nó thì còn chọn k-1 ô trong n-1 ô, không chọn thì chọn k ô trong n-1 ô.
    # Độ phức tạp: thời gian cỡ C(n, k) lời gọi (tăng theo cấp số nhân); bộ nhớ O(n) cho call stack.
    if k < 0 or k > n:        # trường hợp cơ sở: k ngoài khoảng thì không có cách nào
        return 0
    if k == 0 or k == n:      # trường hợp cơ sở: không chọn ô nào hoặc chọn hết đúng 1 cách
        return 1
    # phần ghép: cộng hai trường hợp chọn và không chọn ô cuối
    return choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)


@lru_cache(maxsize=None)
def _choose_memo(n, k):
    """Hàm phụ của giải pháp 2: giống giải pháp 1 nhưng lru_cache nhớ kết quả mỗi cặp (n, k)."""
    if k < 0 or k > n:        # trường hợp cơ sở
        return 0
    if k == 0 or k == n:      # trường hợp cơ sở
        return 1
    # phần ghép: mỗi cặp (n, k) chỉ tính một lần, lần sau lấy từ bộ nhớ
    return _choose_memo(n - 1, k - 1) + _choose_memo(n - 1, k)


def choose_count_v2(n, k):
    """Cùng kết quả với choose_count_v1, cài theo giải pháp thứ hai."""
    # Ý tưởng: cùng công thức đệ quy nhưng ghi nhớ kết quả các bài toán con, không tính lặp lại.
    # Độ phức tạp: thời gian O(n * k) (số cặp (n, k) khác nhau); bộ nhớ O(n * k) cho bảng nhớ + O(n) call stack.
    return _choose_memo(n, k)


def prize_message(n, k):
    """Thông báo trên màn hình trò chơi, dùng giải pháp đã chọn."""
    # Dùng giải pháp 2 vì nhanh với bản đồ 300 ô; thời gian O(n * k).
    if n <= 0 or k <= 0:      # dữ liệu trò chơi sai
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:                 # chọn nhiều ô hơn số ô có
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."
    return f"Có {choose_count_v2(n, k)} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
