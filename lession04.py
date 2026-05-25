print("===== HỆ THỐNG ĐÁNH GIÁ ĐIỀU KIỆN PHẪU THUẬT =====")


age = int(input("Nhập tuổi bệnh nhân: "))
blood_pressure = int(input("Nhập huyết áp tâm thu: "))
blood_sugar = int(input("Nhập đường huyết: "))



if age < 0 or blood_pressure < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")



else:

    if age >= 75:
        print("TỪ CHỐI PHẪU THUẬT")
        print("Lý do: Tuổi bệnh nhân vượt ngưỡng cho phép.")

    else:

        if blood_pressure < 90 or blood_pressure > 140:
            print("TỪ CHỐI PHẪU THUẬT")
            print("Lý do: Huyết áp ngoài giới hạn an toàn.")

        else:

            if blood_sugar >= 150:
                print("TỪ CHỐI PHẪU THUẬT")
                print("Lý do: Đường huyết vượt mức cho phép.")

            else:
                print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")