def tinh_tien_dien():
    while True:
        try:
            so_kwh = float(input("Nhập số kWh tiêu thụ: "))
            if so_kwh < 0:
                print("Số kWh không được âm. Vui lòng nhập lại.")
                continue
            tong_tien = 0
            if so_kwh <= 50:
                tong_tien = so_kwh * 1600
            elif so_kwh <= 100:
                tong_tien = 50 * 1600 + (so_kwh - 50) * 2000
            else:
                tong_tien = (50*1600)+(50*2000)+(so_kwh-100)*2500
            print(f"Tổng tiền điện phải trả: {tong_tien:.0f} VND")

            break
        except ValueError:
            print("Vui lòng nhập một số hợp lệ.")
if __name__ == "__main__":
    tinh_tien_dien()