def normalize_code(code):
    return code.strip().upper()


def has_duplicate_v1(codes):
    normalized = [normalize_code(code) for code in codes]
    n = len(normalized)
    for i in range(n):
        for j in range(i + 1, n):
            if normalized[i] == normalized[j]:
                return True
    return False


def has_duplicate_v2(codes):
    sorted_codes = sorted(normalize_code(code) for code in codes)
    for i in range(len(sorted_codes) - 1):
        if sorted_codes[i] == sorted_codes[i + 1]:
            return True
    return False


def print_check_message(codes):
    if len(codes) == 0:
        return "Chưa có vận đơn để in."
    if has_duplicate_v2(codes):
        return "Phát hiện mã vận đơn trùng, dừng in."
    return f"Không có mã trùng, in {len(codes)} vận đơn."


if __name__ == "__main__":
    batch = ["SPX0001", "SPX0002", "SPX0003", "SPX0004", "SPX0005"]
    print("Lô 5 vận đơn:", has_duplicate_v1(batch), has_duplicate_v2(batch), "|", print_check_message(batch))
    typed = ["SPX0001", " spx0002", "SPX0003", "SPX0002 "]
    print("Lô nhập tay:", has_duplicate_v1(typed), has_duplicate_v2(typed), "|", print_check_message(typed))
    ends = ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]
    print("Trùng ở hai đầu:", has_duplicate_v1(ends), has_duplicate_v2(ends))
    print("Lô sau khi kiểm tra:", ends)
    print("Lô 1 vận đơn:", print_check_message(["SPX0001"]))
    print("Lô rỗng:", print_check_message([]))
