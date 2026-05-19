"""
patient_name
- Nội dung: Họ và tên bệnh nhân
- Kiểu dữ liệu: str

patient_age
- Nội dung: Tuổi bệnh nhân
- Kiểu dữ liệu: int

spo2_level
- Nội dung: Nồng độ oxy trong máu
- Kiểu dữ liệu: int

heart_rate
- Nội dung: Nhịp tim
- Kiểu dữ liệu: int

has_insurance
- Nội dung: Có BHYT hay không
- Kiểu dữ liệu: str

- ý tưởng:
Bước 1:
Hiển thị màn hình chào 

Bước 2:
Thu thập thông tin bệnh nhân 

Bước 3:
Ép kiểu dữ liệu 

Bước 4:
Phân loại mức độ ưu tiên 

Bước 5:
Tính tạm ứng viện phí

Bước 6:
In Phiếu Khám Bệnh Điện Tử

Bước 7:
In Log hệ thống để kiểm tra kiểu dữ liệu
"""

LINE = "=" * 36

print(
    f"{LINE}"
    f"KIOSK PHÂN LUỒNG THÔNG MINH\n"
    f" BỆNH VIỆN ĐA KHOA SỨC KHỎE VÀNG\n"
    f"{LINE}"
)

patient_name = input("Nhập họ và tên bệnh nhân: ")
patient_age = int(input("Nhập tuổi bệnh nhân: "))
spo2_level = int(input("Nhập nồng độ oxy trong máu - SpO2: "))
heart_rate = int(input("Nhập nhịp tim - nhịp/phút: "))
has_insurance = input("Bạn có thẻ BHYT không? (Vui lòng chỉ nhập 'yes' hoặc 'no'): ")

if spo2_level < 90 or heart_rate > 120:
    triage_level = "BÁO ĐỘNG ĐỎ - CẤP CỨU KHẨN"
elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_level = "BÁO ĐỘNG VÀNG - THEO DÕI SÁT"
else:
    triage_level = "XANH - KHÁM THƯỜNG"

base_fee = 500000
if patient_age < 6 or patient_age >= 80:
    medical_fee = 0
elif has_insurance == "yes":
    medical_fee = base_fee * 0.5
else:
    medical_fee = base_fee

print(
    f"\n{LINE}\n"
    f" PHIẾU KHÁM BỆNH ĐIỆN TỬ\n"
    f"{LINE}\n"
    f"Họ tên bệnh nhân: {patient_name}\n"
    f"Tuổi: {patient_age}\n"
    f"SpO2: {spo2_level}%\n"
    f"Nhịp tim: {heart_rate} nhịp/phút\n"
    f"Mức phân luồng: {triage_level}\n"
    f"Tạm ứng viện phí: {medical_fee} VNĐ"
)

print(
    f"\n{LINE}\n"
    f" SYSTEM LOG\n"
    f"{LINE}\n"
    f"patient_name: {type(patient_name)}\n"
    f"patient_age: {type(patient_age)}\n"
    f"spo2_level: {type(spo2_level)}\n"
    f"heart_rate: {type(heart_rate)}\n"
    f"has_insurance: {type(has_insurance)}\n"
    f"medical_fee: {type(medical_fee)}"
)