"""Chương trình menu dòng lệnh bảng xếp hạng Liên Quân. Chạy: python main.py"""
from xep_hang import make_players, top_fast, rank_fast, find_player, apply_match, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def top_menu(players):
    """Chức năng 1: hỏi k (số nguyên dương), in top k "<hạng>. <tên> - <điểm> điểm"."""
    try:
        k = int(input("Số người: "))
        if k <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Số người phải là số nguyên dương")
        return

    for rank, (name, points) in enumerate(top_fast(players, k), start=1):
        print(f"{rank}. {name} - {points} điểm")


def match_menu(players):
    """Chức năng 2: hỏi tên và điểm trận; in điểm mới và hạng mới, hoặc "Lỗi: <thông báo>"."""
    name = input("Tên người chơi: ")
    delta_text = input("Điểm trận (+/-): ")
    try:
        name, points = apply_match(players, name, delta_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    rank = rank_fast(players, name)
    print(f"{name} có {points} điểm, hạng {rank}/{len(players)}.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tra hạng của bản cũ và bản mới với n = 500, 1.000, 2.000."""
    print("n | bản cũ (ms) | bản mới (ms)")
    previous = None
    for n, slow_ms, fast_ms in benchmark(SIZES):
        slow_text = f"{slow_ms:.1f}"
        fast_text = f"{fast_ms:.2f}"
        if previous is not None:
            previous_slow, previous_fast = previous
            slow_text += f" (x{slow_ms / previous_slow:.1f})"
            fast_text += f" (x{fast_ms / previous_fast:.1f})"
        print(f"{n} | {slow_text} | {fast_text}")
        previous = (slow_ms, fast_ms)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    players = make_players()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            top_menu(players)
        elif choice == "2":
            match_menu(players)
        elif choice == "3":
            name = input("Tên người chơi: ")
            player = find_player(players, name)
            if player is None:
                print(f"Không có người chơi {name.strip()}")
            else:
                name, points = player
                rank = rank_fast(players, name)
                print(f"Hạng của {name}: {rank}/{len(players)} ({points} điểm).")
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa bảng xếp hạng. GG!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
