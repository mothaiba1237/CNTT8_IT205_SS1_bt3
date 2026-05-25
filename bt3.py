# PHAN TICH VA THIET KE GIAI PHAP

# 1. INPUT
# - Ho ten benh nhan : string
# - Ma benh an       : string
# - Khoa/phong kham  : string

# 2. OUTPUT
# Hien thi phieu kham benh theo dung dinh dang:
# Benh nhan: [Ho ten] - Ma BA: [Ma benh an] - Chuyen toi: [Khoa/Phong kham]

# 3. GIAI PHAP
# - Su dung ham input() de nhap du lieu
# - Luu du lieu vao cac bien
# - Dung print() de hien thi thong tin

# 4. THUAT TOAN
# B1: Nhap ho ten benh nhan
# B2: Nhap ma benh an
# B3: Nhap khoa/phong kham
# B4: In phieu kham benh
# B5: Ket thuc chuong trinh


# TRIEN KHAI CODE

print("=== TIEP NHAN BENH NHAN ===")

name_patient = input("Nhap ho ten benh nhan: ")
medical_code = input("Nhap ma benh an: ")
department = input("Nhap khoa/phong kham: ")

print("\n=== PHIEU KHAM BENH ===")

print(
    "Benh nhan:",
    name_patient,
    "- Ma BA:",
    medical_code,
    "- Chuyen toi:",
    department
)