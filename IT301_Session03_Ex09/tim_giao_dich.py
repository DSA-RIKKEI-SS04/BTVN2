def normalize(code):
    # Có sẵn: bỏ khoảng trắng hai đầu và đổi sang chữ in hoa.
    return code.strip().upper()


def find_transaction(codes, target, index=0):
    # Trường hợp cơ sở 1: đã duyệt hết danh sách hoặc index vượt quá giới hạn
    if index >= len(codes):
        return -1

    # Trường hợp cơ sở 2: tìm thấy phần tử khớp tại vị trí index
    if normalize(codes[index]) == normalize(target):
        return index

    # Phần ghép: tiếp tục tìm ở phần còn lại của danh sách (index + 1)
    return find_transaction(codes, target, index + 1)


def count_matches(codes, target, index=0):
    # Trường hợp cơ sở: đã duyệt hết danh sách
    if index >= len(codes):
        return 0

    # Phần ghép: cộng 1 nếu phần tử hiện tại khớp, ngược lại cộng 0, rồi đệ quy tiếp
    matched = 1 if normalize(codes[index]) == normalize(target) else 0
    return matched + count_matches(codes, target, index + 1)


def search_message(codes, target):
    clean_target = normalize(target)

    # Bẫy 4: Mã cần tìm trống sau khi loại bỏ khoảng trắng
    if not clean_target:
        return "Mã giao dịch trống, vui lòng nhập lại."

    first_index = find_transaction(codes, clean_target)
    if first_index == -1:
        return f"Không tìm thấy giao dịch {clean_target}."

    total_matches = count_matches(codes, clean_target)
    line_number = first_index + 1

    # Bẫy 2: Mã xuất hiện nhiều lần
    if total_matches > 1:
        return (
            f"Tìm thấy {clean_target} ở dòng {line_number} "
            f"(mã xuất hiện {total_matches} lần, cần kiểm tra trùng)."
        )

    return f"Tìm thấy {clean_target} ở dòng {line_number}."


if __name__ == "__main__":
    sample_codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
    print(search_message(sample_codes, "MM2403"))
    print(search_message(sample_codes, "mm2405 "))
    print(search_message(sample_codes, "MM2402"))
    print(search_message(sample_codes, "MM9999"))
    print(search_message([], "MM2401"))
    print(search_message(sample_codes, "   "))
