NAM_HIEN_TAI = 2025

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]


def find_patient_index(records, patient_id):

    for i in range(len(records)):
        # Dùng startswith để tránh nhầm BN001 với BN0011
        if records[i].startswith(patient_id + "-"):
            return i
    return -1

def display_records(records):

    if len(records) == 0:
        print("He thong hien chua co ho so nao.")
        return

    print("--- DANH SACH BENH NHAN " + "-" * 50)
    for i in range(len(records)):
        phan = records[i].split("-")
        ma = phan[0]
        ten = phan[1]
        nam_sinh = phan[2]
        chan_doan = phan[3]
        print(f"{i + 1}. [{ma}] {ten:<18} | Nam sinh: {nam_sinh} | Chan doan: {chan_doan}")
    print("-" * 74)


def add_patient(records):

    print("--- THEM HO SO BENH NHAN MOI ---")

    ma = input("Nhap ma benh nhan: ").strip().upper()
    if len(ma) == 0:
        print("Ma benh nhan khong duoc de trong!")
        return

    if find_patient_index(records, ma) != -1:
        print("Ma benh nhan da ton tai!")
        return

    ten = input("Nhap ten benh nhan: ").strip().replace("-", " ").title()
    if len(ten) == 0:
        print("Ten benh nhan khong duoc de trong!")
        return

    while True:
        nam_sinh_str = input("Nhap nam sinh: ").strip()
        if not nam_sinh_str.isdigit():
            print("Nam sinh khong hop le, vui long nhap lai!")
            continue
        nam_sinh = int(nam_sinh_str)
        if nam_sinh < 1900 or nam_sinh > NAM_HIEN_TAI:
            print("Nam sinh khong hop le, vui long nhap lai!")
            continue
        break

    chan_doan = input("Nhap chan doan: ").strip().replace("-", " ").capitalize()
    if len(chan_doan) == 0:
        print("Chan doan khong duoc de trong!")
        return

    ho_so_moi = "-".join([ma, ten, str(nam_sinh), chan_doan])
    records.append(ho_so_moi)
    print("Them ho so benh nhan thanh cong!")
    print(f"Du lieu luu: {ho_so_moi}")



def update_diagnosis(records):

    print("--- CAP NHAT CHAN DOAN THEO MA BN ---")

    ma = input("Nhap ma benh nhan can cap nhat: ").strip().upper()
    if len(ma) == 0:
        print("Ma benh nhan khong duoc de trong!")
        return

    vi_tri = find_patient_index(records, ma)
    if vi_tri == -1:
        print(f"Khong tim thay benh nhan mang ma {ma}!")
        return

    phan = records[vi_tri].split("-")
    print(f"Tim thay benh nhan: {phan[1]}")
    print(f"Chan doan hien tai: {phan[3]}")

    chan_doan_moi = input("Nhap chan doan moi: ").strip().replace("-", " ").capitalize()
    if len(chan_doan_moi) == 0:
        print("Chan doan khong duoc de trong!")
        return

    phan[3] = chan_doan_moi
    records[vi_tri] = "-".join(phan)
    print("Cap nhat chan doan thanh cong!")
    print(f"Du lieu moi: {records[vi_tri]}")


def generate_age_report(records):
    if len(records) == 0:
        print("He thong hien chua co ho so nao.")
        return

    tre_em = 0
    truong_thanh = 0
    cao_tuoi = 0

    for ho_so in records:
        phan = ho_so.split("-")
        tuoi = NAM_HIEN_TAI - int(phan[2])

        if tuoi < 16:
            tre_em += 1
        elif tuoi <= 60:
            truong_thanh += 1
        else:
            cao_tuoi += 1

    print("--- BAO CAO PHAN LOAI THEO DO TUOI ---")
    print(f"Tre em: {tre_em} benh nhan")
    print(f"Truong thanh: {truong_thanh} benh nhan")
    print(f"Nguoi cao tuoi: {cao_tuoi} benh nhan")
    print("--------------------------------------")


def main():
    while True:
        print("\n===== HE THONG QUAN LY BENH AN RIKKEI HOSPITAL =====")
        print("1. Xem danh sach ho so benh an")
        print("2. Them ho so benh nhan moi")
        print("3. Cap nhat chan doan theo Ma BN")
        print("4. Bao cao phan loai theo do tuoi")
        print("5. Thoat chuong trinh")
        print("==================================================")

        lua_chon = input("Chon chuc nang (1-5): ").strip()

        if lua_chon == "1":
            display_records(patient_records)
        elif lua_chon == "2":
            add_patient(patient_records)
        elif lua_chon == "3":
            update_diagnosis(patient_records)
        elif lua_chon == "4":
            generate_age_report(patient_records)
        elif lua_chon == "5":
            print("Cam on bac si da su dung he thong!")
            break
        else:
            print("Lua chon khong hop le, vui long nhap so tu 1-5!")


main()