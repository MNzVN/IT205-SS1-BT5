print("   KIOSK KHAI BAO Y TE - BENH VIEN SUC KHOE VANG")
print("Vui long nhap day du thong tin ben duoi.")

# KHOI THU THAP DU LIEU

patient_id = input(
    "Nhap ma benh nhan: "
)

patient_name = input(
    "Nhap ho va ten day du: "
)

patient_age = input(
    "Nhap tuoi benh nhan bang so nguyen: "
)

body_temperature = input(
    "Nhap nhiet do co the theo do C: "
)

heart_rate = input(
    "Nhap nhip tim theo BPM: "
)

body_weight = input(
    "Nhap can nang theo kg: "
)

blood_pressure = input(
    "Nhap huyet ap theo dinh dang TamThu/TamTruong (Vi du: 120/80): "
)

# KHOI XU LY EP KIEU

patient_age = int(patient_age)
body_temperature = float(body_temperature)
heart_rate = int(heart_rate)
body_weight = float(body_weight)

# KHOI HIEN THI PHIEU KHAM BENH

print()
print("           PHIEU KHAM BENH DIEN TU")
print(f"Ma benh nhan      : {patient_id}")
print(f"Ho ten            : {patient_name}")
print(f"Tuoi              : {patient_age}")
print(f"Nhiet do co the   : {body_temperature} do C")
print(f"Nhip tim          : {heart_rate} BPM")
print(f"Can nang          : {body_weight} kg")
print(f"Huyet ap          : {blood_pressure}")


# Log he thong

print()
print("SYSTEM LOG")
print(f"patient_id        = {type(patient_id)}")
print(f"patient_name      = {type(patient_name)}")
print(f"patient_age       = {type(patient_age)}")
print(f"body_temperature  = {type(body_temperature)}")
print(f"heart_rate        = {type(heart_rate)}")
print(f"body_weight       = {type(body_weight)}")
print(f"blood_pressure    = {type(blood_pressure)}")
