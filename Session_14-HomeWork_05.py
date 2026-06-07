student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]

def find_student(records, student_id):
    for i, s in enumerate(records):
        if s["student_id"] == student_id:
            return i
    return -1


def validate_positive_int(value_input):
    try:
        value = int(value_input)
        if value > 0:
            return value
        return None
    except ValueError:
        return None


def validate_multiplier(value_input):
    try:
        value = float(value_input)
        if 1.0 <= value <= 3.0:
            return value
        return None
    except ValueError:
        return None


def get_status(current_points):
    if current_points < 500:
        return "Can tich luy them"
    elif current_points <= 1500:
        return "Thanh vien tiem nang"
    else:
        return "Thanh vien uu tu"


def display_statements(records):
    print("\n--- SAO KE DIEM SO ---")
    if len(records) == 0:
        print("He thong chua co du lieu hoc vien.")
        return
    for i, s in enumerate(records):
        status = get_status(s["current_points"])
        print(
            f"{i + 1}. Ma: {s['student_id']} | "
            f"Ten: {s['name']:<18} | "
            f"Hien co: {s['current_points']:<5} | "
            f"Da tieu: {s['spent_points']:<5} | "
            f"Hoan tra: {s['refunded_points']:<4} | "
            f"He so: x{s['multiplier']} | "
            f"Trang thai: {status}"
        )
    print("----------------------")


def redeem_rewards(records):
    print("\n--- DOI DIEM LAY PHAN THUONG ---")
    student_id = input("Nhap ma hoc vien doi qua: ").strip().upper()
    index = find_student(records, student_id)
    if index == -1:
        print("Khong tim thay ho so hoc vien!")
        return

    student = records[index]
    print(f"Tim thay: {student['name']} | Diem hien co: {student['current_points']}")

    while True:
        points_input = input("Nhap so diem can tieu: ").strip()
        points = validate_positive_int(points_input)
        if points is None:
            print("Vui long nhap so nguyen duong!")
            continue
        if points > student["current_points"]:
            print("So du diem khong du de thuc hien giao dich!")
            continue
        break

    student["current_points"] -= points
    student["spent_points"] += points
    print(
        f"Giao dich thanh cong! '{student['name']}' da tieu {points} diem. "
        f"So du con lai: {student['current_points']} diem."
    )


def appeal_score(records):
    print("\n--- PHUC KHAO BAI THI ---")
    student_id = input("Nhap ma hoc vien can phuc khao: ").strip().upper()
    index = find_student(records, student_id)
    if index == -1:
        print("Khong tim thay ho so hoc vien!")
        return

    student = records[index]
    print(f"Tim thay: {student['name']} | Diem da tieu: {student['spent_points']}")

    while True:
        points_input = input("Nhap so diem hoan lai: ").strip()
        points = validate_positive_int(points_input)
        if points is None:
            print("Vui long nhap so nguyen duong!")
            continue
        if points > student["spent_points"]:
            print("Khong the hoan so diem lon hon tong diem da tieu!")
            continue
        break

    student["spent_points"] -= points
    student["current_points"] += points
    student["refunded_points"] += points
    print(f"Hoan diem thanh cong! '{student['name']}' duoc cong lai {points} diem.")


def activate_multiplier(records):
    print("\n--- KICH HOAT HE SO NHAN DIEM ---")
    student_id = input("Nhap ma hoc vien nhan he so: ").strip().upper()
    index = find_student(records, student_id)
    if index == -1:
        print("Khong tim thay ho so hoc vien!")
        return

    student = records[index]
    print(f"Tim thay: {student['name']} | He so hien tai: x{student['multiplier']}")

    while True:
        multiplier_input = input("Nhap he so nhan moi (1.0 - 3.0): ").strip()
        multiplier = validate_multiplier(multiplier_input)
        if multiplier is None:
            print("He so nhan khong hop le. Chi chap nhan so tu 1.0 den 3.0!")
            continue
        break

    student["multiplier"] = multiplier
    print(f"Da kich hoat he so x{multiplier} cho hoc vien '{student['name']}'.")


def grade_assignment(records):
    print("\n--- CHAM BAI ---")
    student_id = input("Nhap ma hoc vien vua nop bai: ").strip().upper()
    index = find_student(records, student_id)
    if index == -1:
        print("Khong tim thay ho so hoc vien!")
        return

    student = records[index]

    while True:
        points_input = input("Nhap so diem goc dat duoc: ").strip()
        points = validate_positive_int(points_input)
        if points is None:
            print("Vui long nhap so nguyen duong!")
            continue
        break

    actual_points = int(points * student["multiplier"])
    student["current_points"] += actual_points
    print(
        f"He so hien tai cua '{student['name']}' la x{student['multiplier']}. "
        f"Diem thuc nhan: {actual_points}."
    )
    print(f"Da cong {actual_points} diem vao tai khoan!")

def main():
    menu_items = [
        "1. Hien thi sao ke diem so",
        "2. Doi diem lay phan thuong",
        "3. Phuc khao bai thi (Hoan diem)",
        "4. Kich hoat (He so nhan diem)",
        "5. Cham bai (Them diem)",
        "6. Thoat chuong trinh"
    ]

    title = "HE THONG NGAN HANG DIEM SO RIKKEI ACADEMY"
    border_width = max(len(title), max(len(item) for item in menu_items)) + 4

    while True:
        print("\n" + "=" * border_width)
        print(title.center(border_width))
        print("=" * border_width)
        for item in menu_items:
            print(item)
        print("=" * border_width)

        choice = input("Chon chuc nang (1-6): ").strip()

        match choice:
            case "1":
                display_statements(student_records)
            case "2":
                redeem_rewards(student_records)
            case "3":
                appeal_score(student_records)
            case "4":
                activate_multiplier(student_records)
            case "5":
                grade_assignment(student_records)
            case "6":
                print("Cam on ban da su dung he thong. Hen gap lai!")
                break
            case _:
                print("Lua chon khong hop le, vui long nhap lai!")


if __name__ == "__main__":
    main()