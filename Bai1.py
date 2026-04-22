import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
def quan_ly_diem_sinh_vien():
    danh_sach_sv = []

    print("Nhập thông tin sinh viên (Nhập '0' để dừng)")
    while True:
        ten = input("Nhập tên sinh viên: ")
        if ten == '0':
            break
        
        try:
            diem = float(input(f"Nhập điểm cho {ten}: "))

            danh_sach_sv.append({"ten": ten, "diem": diem})
        except ValueError:
            print("Điểm phải là một con số. Vui lòng nhập lại sinh viên này.")

    if not danh_sach_sv:
        print("Danh sách trống. Chương trình kết thúc.")
        return

    tong_diem = sum(sv['diem'] for sv in danh_sach_sv)
    diem_trung_binh = tong_diem / len(danh_sach_sv)
    sv_cao_nhat = max(danh_sach_sv, key=lambda x: x['diem'])

    print("\n--- Kết quả thống kê ---")
    print(f"Điểm trung bình cả lớp: {diem_trung_binh:.2f}")
    print(f"Sinh viên có điểm cao nhất: {sv_cao_nhat['ten']} ({sv_cao_nhat['diem']})")

    try:
        with open("diem_thi.txt", "w", encoding="utf-8") as f:
            f.write(f"{'Tên Sinh Viên':<25} | {'Điểm':<5}\n")
            f.write("-" * 35 + "\n")
            for sv in danh_sach_sv:
                f.write(f"{sv['ten']:<25} | {sv['diem']:<5}\n")
        print("\nĐã xuất danh sách vào file 'diem_thi.txt' thành công!")
    except Exception as e:
        print(f"Có lỗi khi ghi file: {e}")

if __name__ == "__main__":
    quan_ly_diem_sinh_vien()