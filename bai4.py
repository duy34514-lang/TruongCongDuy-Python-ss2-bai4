age = int(input('nhập tuổi bệnh nhân'))
Systolic_Blood_Pressure = int(input('nhập huyết áp bệnh nhân'))
Blood_Sugar = int(input('tỉ lệ đường trong máu của bệnh nhân'))
if age > 75 or age < 0:
    print("TỪ CHỐI PHẪU THUẬT")
elif Systolic_Blood_Pressure > 140 or Systolic_Blood_Pressure < 40:
    print("TỪ CHỐI PHẪU THUẬT")
elif Blood_Sugar > 150 or Blood_Sugar < 0 :
    print("TỪ CHỐI PHẪU THUẬT")
else:
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")