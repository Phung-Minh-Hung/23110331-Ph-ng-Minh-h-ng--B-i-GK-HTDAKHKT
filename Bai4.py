import random

def tro_choi_keo_bua_bao():
    lua_chon_may = ["Kéo", "Búa", "Bao"]
    thang = 0
    thua = 0
    hoa = 0

    print("--- CHƯƠNG TRÌNH TRÒ CHƠI KÉO - BÚA - BAO ---")
    
    try:
        so_hiep = int(input("Nhập số hiệp bạn muốn chơi: "))
    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")
        return

    for hiep in range(1, so_hiep + 1):
        print(f"\n--- Hiệp {hiep} ---")
        user_choice = input("Nhập lựa chọn của bạn (Kéo, Búa, Bao): ").capitalize().strip()
        
        if user_choice not in lua_chon_may:
            print("Lựa chọn không hợp lệ! Bạn bị mất hiệp này.")
            thua += 1
            continue

        computer_choice = random.choice(lua_chon_may)
        print(f"Máy tính chọn: {computer_choice}")

        if user_choice == computer_choice:
            print("Kết quả: Hòa!")
            hoa += 1
        elif (user_choice == "Kéo" and computer_choice == "Bao") or \
             (user_choice == "Búa" and computer_choice == "Kéo") or \
             (user_choice == "Bao" and computer_choice == "Búa"):
            print("Kết quả: Bạn Thắng!")
            thang += 1
        else:
            print("Kết quả: Bạn Thua!")
            thua += 1

    print("\n" + "="*30)
    print("TỔNG KẾT TRẬN ĐẤU:")
    print(f"Thắng: {thang} | Thua: {thua} | Hòa: {hoa}")

    try:
        with open("ket_qua_game.txt", "w", encoding="utf-8") as f:
            f.write("--- TỔNG KẾT TỈ SỐ TRẬN ĐẤU ---\n")
            f.write(f"Tổng số hiệp đã chơi: {so_hiep}\n")
            f.write(f"Số trận thắng: {thang}\n")
            f.write(f"Số trận thua: {thua}\n")
            f.write(f"Số trận hòa: {hoa}\n")
            f.write("="*30)
        print("\nĐã lưu kết quả vào file 'ket_qua_game.txt' thành công!")
    except Exception as e:
        print(f"Lỗi khi lưu file: {e}")

if __name__ == "__main__":
    tro_choi_keo_bua_bao()