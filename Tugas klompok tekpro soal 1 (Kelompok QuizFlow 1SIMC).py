#TUGAS KLOMPOK TEKPRO
# Lucas Tan - 2631112
# Stefanie Chelsea - 2631128
# Michael - 2631106
# Ausvilno Derrick - 2631048
# Bella Enzerica - 2631209


# Data awal mahasiswa: [npm, name, assignment, midterm, final_exam, attendance]
students = [
    [2531001, "Andi", 80, 75, 88, 14],
    [2531002, "Siti", 90, 85, 92, 13],
    [2531003, "Budi", 70, 60, 55, 12],
    [2531004, "Rina", 85, 78, 80, 9],
    [2531005, "Dewi", 60, 50, 40, 14],
    [2531006, "Yoga", 75, 82, 70, 11],
]

# Konfigurasi huruf mutu dan batas bawah nilai akhir
grade_names = ["A", "A-", "B+", "B", "B-", "C+", "C", "D", "E"]
grade_limits = [85, 80, 75, 70, 65, 60, 55, 45, 0]

# Jumlah mahasiswa per huruf mutu (dihitung ulang setiap statistik ditampilkan)
grade_count = [0] * len(grade_names)

PASSING_GRADES = {"A", "A-", "B+", "B", "B-", "C+", "C"}
MIN_ATTENDANCE = 11


def read_int_in_range(prompt, min_val, max_val):
    """Membaca input bilangan bulat dalam rentang [min_val, max_val] tanpa crash."""
    while True:
        raw_value = input(prompt).strip()
        if raw_value == "":
            print("Input tidak boleh kosong. Masukkan angka bulat.")
            continue

        is_valid_int = True
        if raw_value[0] == "-":
            if len(raw_value) == 1 or not raw_value[1:].isdigit():
                is_valid_int = False
        else:
            if not raw_value.isdigit():
                is_valid_int = False

        if not is_valid_int:
            print("Input harus berupa angka bulat. Coba lagi.")
            continue

        number = int(raw_value)
        if number < min_val or number > max_val:
            print(f"Nilai harus berada di antara {min_val} sampai {max_val}. Coba lagi.")
            continue

        return number


def read_non_empty_string(prompt):
    """Membaca input teks yang tidak boleh kosong."""
    while True:
        text = input(prompt).strip()
        if text == "":
            print("Input tidak boleh kosong. Coba lagi.")
            continue
        return text


def find_student_index_by_npm(student_list, npm):
    """Mencari indeks mahasiswa berdasarkan NPM. Mengembalikan -1 jika tidak ditemukan."""
    for idx in range(len(student_list)):
        if student_list[idx][0] == npm:
            return idx
    return -1


def read_valid_npm(student_list, must_be_unique=True):
    """Membaca NPM 7 digit angka; jika must_be_unique=True, pastikan belum terdaftar."""
    while True:
        npm = read_int_in_range("Masukkan NPM (7 digit): ", 1000000, 9999999)
        existing_idx = find_student_index_by_npm(student_list, npm)

        if must_be_unique and existing_idx != -1:
            print(f"NPM {npm} sudah terdaftar. Masukkan NPM lain.")
            continue

        if not must_be_unique and existing_idx == -1:
            print(f"NPM {npm} tidak ditemukan.")
            continue

        return npm


def calculate_final_score(assignment, midterm, final_exam):
    """Menghitung nilai akhir: 20% tugas + 30% UTS + 50% UAS (2 desimal)."""
    score = 0.20 * assignment + 0.30 * midterm + 0.50 * final_exam
    return round(score, 2)


def determine_grade_and_status(final_score, attendance):
    """
    Menentukan huruf mutu dan status kelulusan.
    Jika kehadiran < 11, huruf mutu E dengan keterangan 'E (kehadiran)' dan TIDAK LULUS.
    """
    if attendance < MIN_ATTENDANCE:
        return "E", "E (kehadiran)", "TIDAK LULUS"

    grade = "E"
    for idx in range(len(grade_names)):
        if final_score >= grade_limits[idx]:
            grade = grade_names[idx]
            break

    status = "LULUS" if grade in PASSING_GRADES else "TIDAK LULUS"
    return grade, grade, status


def display_student_table(student_list):
    """Menampilkan seluruh data mahasiswa beserta nilai akhir, huruf mutu, dan status."""
    print("\n=== DAFTAR NILAI MAHASISWA ===")
    if len(student_list) == 0:
        print("Belum ada data mahasiswa.")
        return

    header = (
        f"{'NPM':<9} {'Nama':<12} {'Tugas':>6} {'UTS':>6} {'UAS':>6} "
        f"{'Hadir':>6} {'NA':>7} {'Huruf':<15} {'Keterangan'}"
    )
    print(header)
    print("-" * len(header))

    for student in student_list:
        npm, name, assignment, midterm, final_exam, attendance = student
        final_score = calculate_final_score(assignment, midterm, final_exam)
        _, grade_label, status = determine_grade_and_status(final_score, attendance)
        print(
            f"{npm:<9} {name:<12} {assignment:>6} {midterm:>6} {final_exam:>6} "
            f"{attendance:>6} {final_score:>7.2f} {grade_label:<15} {status}"
        )


def add_student(student_list):
    """Menambahkan mahasiswa baru dengan validasi NPM, nama, nilai, dan kehadiran."""
    print("\n=== TAMBAH MAHASISWA ===")
    npm = read_valid_npm(student_list, must_be_unique=True)
    name = read_non_empty_string("Masukkan nama mahasiswa: ")
    assignment = read_int_in_range("Masukkan nilai Tugas (0-100): ", 0, 100)
    midterm = read_int_in_range("Masukkan nilai UTS (0-100): ", 0, 100)
    final_exam = read_int_in_range("Masukkan nilai UAS (0-100): ", 0, 100)
    attendance = read_int_in_range("Masukkan kehadiran (0-14): ", 0, 14)

    new_record = [npm, name, assignment, midterm, final_exam, attendance]
    student_list.append(new_record)
    print(f"Data mahasiswa {name} ({npm}) berhasil ditambahkan.")


def update_student_score(student_list):
    """Mengubah salah satu komponen nilai atau kehadiran mahasiswa berdasarkan NPM."""
    print("\n=== UBAH NILAI MAHASISWA ===")
    if len(student_list) == 0:
        print("Belum ada data mahasiswa untuk diubah.")
        return

    npm = read_valid_npm(student_list, must_be_unique=False)
    idx = find_student_index_by_npm(student_list, npm)
    student = student_list[idx]

    print(f"Mahasiswa dipilih: {student[1]} (NPM: {student[0]})")
    print("Pilih komponen yang ingin diubah:")
    print("1. Tugas")
    print("2. UTS")
    print("3. UAS")
    print("4. Kehadiran")

    choice = read_int_in_range("Pilihan komponen (1-4): ", 1, 4)

    if choice == 1:
        student[2] = read_int_in_range("Masukkan nilai Tugas baru (0-100): ", 0, 100)
        print("Nilai Tugas berhasil diperbarui.")
    elif choice == 2:
        student[3] = read_int_in_range("Masukkan nilai UTS baru (0-100): ", 0, 100)
        print("Nilai UTS berhasil diperbarui.")
    elif choice == 3:
        student[4] = read_int_in_range("Masukkan nilai UAS baru (0-100): ", 0, 100)
        print("Nilai UAS berhasil diperbarui.")
    else:
        student[5] = read_int_in_range("Masukkan Kehadiran baru (0-14): ", 0, 14)
        print("Kehadiran berhasil diperbarui.")


def search_students(student_list):
    """Mencari mahasiswa berdasarkan NPM atau potongan nama (case-insensitive)."""
    print("\n=== CARI MAHASISWA ===")
    if len(student_list) == 0:
        print("Data mahasiswa masih kosong.")
        return

    keyword = read_non_empty_string("Masukkan kata kunci (NPM atau nama): ").lower()
    matches = []

    for student in student_list:
        npm_str = str(student[0]).lower()
        name_str = student[1].lower()
        if keyword in npm_str or keyword in name_str:
            matches.append(student)

    if len(matches) == 0:
        print(f"Tidak ada mahasiswa yang cocok dengan kata kunci '{keyword}'.")
        return

    print(f"Ditemukan {len(matches)} mahasiswa:")
    display_student_table(matches)


def reset_grade_count():
    """Mengatur ulang list grade_count menjadi nol sesuai jumlah huruf mutu."""
    for idx in range(len(grade_count)):
        grade_count[idx] = 0


def show_class_statistics(student_list):
    """Menampilkan statistik kelas dan memperbarui list grade_count."""
    print("\n=== STATISTIK KELAS ===")
    total_students = len(student_list)
    if total_students == 0:
        print("Jumlah mahasiswa : 0")
        print("Belum ada data nilai untuk dihitung statistiknya.")
        return

    reset_grade_count()

    total_score = 0.0
    highest_score = -1.0
    highest_name = ""
    lowest_score = 101.0
    lowest_name = ""
    passed_count = 0
    failed_count = 0

    for student in student_list:
        _, name, assignment, midterm, final_exam, attendance = student
        final_score = calculate_final_score(assignment, midterm, final_exam)
        grade_code, _, status = determine_grade_and_status(final_score, attendance)

        total_score += final_score

        if final_score > highest_score:
            highest_score = final_score
            highest_name = name

        if final_score < lowest_score:
            lowest_score = final_score
            lowest_name = name

        if status == "LULUS":
            passed_count += 1
        else:
            failed_count += 1

        for g_idx in range(len(grade_names)):
            if grade_names[g_idx] == grade_code:
                grade_count[g_idx] += 1
                break

    average_score = round(total_score / total_students, 2)

    distribution_parts = []
    for g_idx in range(len(grade_names)):
        if grade_count[g_idx] > 0:
            distribution_parts.append(f"{grade_names[g_idx]}={grade_count[g_idx]}")

    print(f"Jumlah mahasiswa : {total_students}")
    print(f"Rata-rata kelas  : {average_score:.2f}")
    print(f"Tertinggi        : {highest_name} ({highest_score:.2f})")
    print(f"Terendah         : {lowest_name} ({lowest_score:.2f})")
    print(f"Lulus            : {passed_count}")
    print(f"Tidak lulus      : {failed_count}")
    print("Distribusi       : " + " ".join(distribution_parts))


def show_top_three(student_list):
    """
    Menampilkan peringkat 3 besar menggunakan loop berulang tanpa sort() atau sorted().
    Mahasiswa yang mendapat E karena kehadiran tidak diikutsertakan.
    """
    print("\n=== PERINGKAT 3 BESAR ===")
    eligible_entries = []

    for student in student_list:
        _, name, assignment, midterm, final_exam, attendance = student
        final_score = calculate_final_score(assignment, midterm, final_exam)
        grade_code, _, _ = determine_grade_and_status(final_score, attendance)

        if attendance < MIN_ATTENDANCE and grade_code == "E":
            continue

        eligible_entries.append([name, final_score])

    if len(eligible_entries) == 0:
        print("Tidak ada mahasiswa yang memenuhi syarat untuk peringkat.")
        return

    rank_limit = 3 if len(eligible_entries) >= 3 else len(eligible_entries)
    picked_indices = []

    for rank in range(1, rank_limit + 1):
        best_idx = -1
        best_score = -1.0

        for idx in range(len(eligible_entries)):
            if idx in picked_indices:
                continue
            current_score = eligible_entries[idx][1]
            if current_score > best_score:
                best_score = current_score
                best_idx = idx

        if best_idx == -1:
            break

        picked_indices.append(best_idx)
        best_name = eligible_entries[best_idx][0]
        print(f"{rank}. {best_name} {best_score:.2f}")


def show_menu():
    """Menampilkan menu utama aplikasi."""
    print("\n=== MENU UTAMA PENGOLAHAN NILAI ===")
    print("1 Lihat daftar nilai")
    print("2 Tambah mahasiswa")
    print("3 Ubah nilai mahasiswa")
    print("4 Cari mahasiswa")
    print("5 Statistik kelas")
    print("6 Peringkat 3 besar")
    print("0 Keluar")


def main():
    """Menjalankan loop utama aplikasi."""
    while True:
        show_menu()
        choice = read_int_in_range("Pilih menu (0-6): ", 0, 6)

        if choice == 0:
            print("Program selesai. Terima kasih.")
            break
        elif choice == 1:
            display_student_table(students)
        elif choice == 2:
            add_student(students)
        elif choice == 3:
            update_student_score(students)
        elif choice == 4:
            search_students(students)
        elif choice == 5:
            show_class_statistics(students)
        elif choice == 6:
            show_top_three(students)


if __name__ == "__main__":
    main()
