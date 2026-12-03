from tim_giao_dich import normalize, find_transaction, count_matches, search_message


def test_muc_1_chuan_hoa():
    sample = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
    assert find_transaction(sample, "mm2405 ") == 4
    assert search_message(sample, "mm2405 ") == "Tìm thấy MM2405 ở dòng 5."
    print("[ĐẠT] Mục 1 (Bẫy 1): Mã viết thường, thừa khoảng trắng")


def test_muc_2_trung_lap():
    sample = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
    assert find_transaction(sample, "MM2402") == 1
    assert count_matches(sample, "MM2402") == 2
    assert search_message(sample, "MM2402") == (
        "Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng)."
    )
    print("[ĐẠT] Mục 2 (Bẫy 2): Mã bị trùng")


def test_muc_3_danh_sach_rong():
    assert find_transaction([], "MM2401") == -1
    assert count_matches([], "MM2401") == 0
    assert search_message([], "MM2401") == "Không tìm thấy giao dịch MM2401."
    print("[ĐẠT] Mục 3 (Bẫy 3): Danh sách rỗng")


def test_muc_4_ma_trong():
    sample = ["MM2401", " mm2402"]
    assert search_message(sample, "   ") == "Mã giao dịch trống, vui lòng nhập lại."
    assert search_message([], "") == "Mã giao dịch trống, vui lòng nhập lại."
    print("[ĐẠT] Mục 4 (Bẫy 4): Mã cần tìm trống")


def test_muc_5_danh_sach_dai():
    long_codes = [f"MM{i:04d}" for i in range(1, 601)]
    assert find_transaction(long_codes, "MM0600") == 599
    assert count_matches(long_codes, "MM0600") == 1
    assert search_message(long_codes, "MM0600") == "Tìm thấy MM0600 ở dòng 600."
    print("[ĐẠT] Mục 5 (Bẫy 5): Danh sách dài 600 giao dịch")


if __name__ == "__main__":
    test_muc_1_chuan_hoa()
    test_muc_2_trung_lap()
    test_muc_3_danh_sach_rong()
    test_muc_4_ma_trong()
    test_muc_5_danh_sach_dai()
    print("\n>>> TẤT CẢ 5 MỤC KIỂM TRA ĐỀU ĐẠT!")
