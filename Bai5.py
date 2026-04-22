import matplotlib.pyplot as plt

def phan_tich_luong_mua():
    du_lieu_mua = {
        'Thang 1': 45.5,
        'Thang 2': 112.0,
        'Thang 3': 89.5
    }

    tong_luong_mua = sum(du_lieu_mua.values())
    thang_it_nhat = min(du_lieu_mua, key=du_lieu_mua.get)
    luong_mua_it_nhat = du_lieu_mua[thang_it_nhat]

    print(f"Tổng lượng mưa Quý 1: {tong_luong_mua} mm")
    print(f"Tháng có lượng mưa ít nhất: {thang_it_nhat} ({luong_mua_it_nhat} mm)")

    thang = list(du_lieu_mua.keys())
    luong_mua = list(du_lieu_mua.values())

    plt.figure(figsize=(8, 5)) 
    plt.plot(thang, luong_mua, marker='o', linestyle='-', color='b', label='Lượng mưa (mm)')
    plt.title("Biểu đồ sự biến động lượng mưa Quý 1", fontsize=14)
    plt.xlabel("Tháng", fontsize=12)
    plt.ylabel("Lượng mưa (mm)", fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    print("\nĐang hiển thị biểu đồ...")
    plt.show()

if __name__ == "__main__":
    phan_tich_luong_mua()