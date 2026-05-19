age = int(input('Nhập tuổi của bệnh nhân'));
sbp = int(input('Nhập huyết áp của bênh nhân'));
sugar = int(input('Nhập đường huyết của bệnh nhân'))
if age < 0 or sbp < 0 or sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")
if age < 75 and 90 <= sbp <= 140 and sugar < 150:
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
else:
    print("TỪ CHỐI PHẪU THUẬT")
