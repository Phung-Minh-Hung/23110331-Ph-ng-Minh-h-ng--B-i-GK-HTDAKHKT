def chuan_hoa_ma_sp(danh_sach_ma):
    def chuan_hoa(ma):
        return ma.replace(" ", "").upper()
    danh_sach_da_chuan_hoa = [chuan_hoa(ma) for ma in danh_sach_ma]
    danh_sach_da_chuan_hoa.sort(reverse=True)
    
    return danh_sach_da_chuan_hoa
    
danh_sach_goi_y = [" sp-001 ", "SP-002 ", " sP-003", "  aP-005", "Bp-004"]

print("Danh sách gốc:", danh_sach_goi_y)

ket_qua = chuan_hoa_ma_sp(danh_sach_goi_y)

print("Danh sách sau khi chuẩn hóa và sắp xếp giảm dần:")
print(ket_qua)