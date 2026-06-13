patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B",  "Nu",  "Sot Xuat Huyet"]
]


def validate_gender(gender_input):

    gender_clean = gender_input.strip().lower()
    return gender_clean == "nam" or gender_clean == "nu"


def find_patient_index(patient_list, patient_id):

    patient_id = patient_id.strip().upper()
    for i in range(len(patient_list)):
        if patient_list[i][0] == patient_id:
            return i
    return -1


def display_patients(patient_list):

    if len(patient_list) == 0:
        print("Hien khong co benh nhan nao dang dieu tri.")
        return

    print("----- DANH SACH BENH NHAN DANG DIEU TRI -----")
    for i in range(len(patient_list)):
        bn = patient_list[i]
        print(f"{i + 1}. Ma: {bn[0]} | Ten: {bn[1]} | Gioi tinh: {bn[2]} | Benh: {bn[3]}")


def add_patient(patient_list):
 
    print("----- TIEP NHAN BENH NHAN MOI -----")

    ma = input("Nhap ma benh nhan: ").strip().upper()
    if len(ma) == 0:
        print("Ma benh nhan khong duoc de trong!")
        return

    if find_patient_index(patient_list, ma) != -1:
        print("Ma benh nhan da ton tai trong he thong, vui long kiem tra lai!")
        return

    ten = input("Nhap ten benh nhan: ").strip().title()
    if len(ten) == 0:
        print("Ten benh nhan khong duoc de trong!")
        return

    while True:
        gioi_tinh_str = input("Nhap gioi tinh Nam/Nu: ").strip()
        if validate_gender(gioi_tinh_str):
            gioi_tinh = gioi_tinh_str.strip().title()
            break
        print("Gioi tinh khong hop le, vui long nhap lai!")

    chan_doan = input("Nhap chan doan benh: ").strip().capitalize()
    if len(chan_doan) == 0:
        print("Chan doan benh khong duoc de trong!")
        return

    patient_list.append([ma, ten, gioi_tinh, chan_doan])
    print("Tiep nhan benh nhan thanh cong!")


def update_diagnosis(patient_list):

    print("----- CAP NHAT CHAN DOAN BENH -----")

    ma = input("Nhap ma benh nhan can cap nhat: ").strip().upper()
    if len(ma) == 0:
        print("Ma benh nhan khong duoc de trong!")
        return

    vi_tri = find_patient_index(patient_list, ma)
    if vi_tri == -1:
        print(f"Khong tim thay ho so mang ma {ma}!")
        return

    print(f"Tim thay benh nhan: {patient_list[vi_tri][1]}")
    print(f"Chan doan hien tai: {patient_list[vi_tri][3]}")

    chan_doan_moi = input("Nhap chan doan moi: ").strip().capitalize()
    if len(chan_doan_moi) == 0:
        print("Chan doan benh khong duoc de trong!")
        return

    patient_list[vi_tri][3] = chan_doan_moi
    print("Cap nhat chan doan benh thanh cong!")


def search_by_disease(patient_list):

    print("----- TIM KIEM BENH NHAN THEO TEN BENH -----")

    tu_khoa = input("Nhap tu khoa ten benh: ").strip()
    if len(tu_khoa) == 0:
        print("Tu khoa tim kiem khong duoc de trong!")
        return

    print("Ket qua tim kiem:")
    dem = 0

    for bn in patient_list:
        if tu_khoa.lower() in bn[3].lower():
            dem += 1
            print(f"{dem}. Ma: {bn[0]} | Ten: {bn[1]} | Gioi tinh: {bn[2]} | Benh: {bn[3]}")

    if dem == 0:
        print("Khong tim thay benh nhan nao phu hop.")

    print(f"Co tong cong {dem} benh nhan mac benh lien quan den '{tu_khoa}'.")


def main():
    while True:
        print("\n===== HE THONG QUAN LY BENH NHAN RIKKEI =====")
        print("1. Hien thi danh sach benh nhan")
        print("2. Tiep nhan benh nhan moi")
        print("3. Cap nhat chan doan benh theo ma BN")
        print("4. Tim kiem va thong ke theo ten benh")
        print("5. Thoat chuong trinh")
        print("===========================================")

        lua_chon = input("Nhap lua chon cua ban: ").strip()

        if lua_chon == "1":
            display_patients(patients)
        elif lua_chon == "2":
            add_patient(patients)
        elif lua_chon == "3":
            update_diagnosis(patients)
        elif lua_chon == "4":
            search_by_disease(patients)
        elif lua_chon == "5":
            print("Cam on bac si da su dung he thong!")
            break
        else:
            print("Lua chon khong hop le, vui long nhap so tu 1-5!")


main()