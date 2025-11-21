print("========= CHATBOT KELAS =========")

# ============================================
#           JADWAL PELAJARAN
# ============================================

jadwal_pelajaran = {
    "senin": [
        ("07:00 - 07:30", "Upacara", "-"),
        ("07:30 - 09:40", "Matematika", "Bu Sari"),
        ("09:40 - 10:05", "Istirahat", "-"),
        ("10:05 - 11:35", "IPA", "Pak Rudi"),
        ("11:35 - 12:05", "Istirahat", "-"),
        ("12:05 - 12:50", "Bahasa Indonesia", "Bu Anita")
    ],
    "selasa": [
        ("07:00 - 08:00", "PPKN", "Pak Dimas"),
        ("08:00 - 09:40", "Penjaskes", "Pak Arif"),
        ("09:40 - 10:05", "Istirahat", "-"),
        ("10:05 - 11:35", "IPS", "Bu Ayu"),
        ("11:35 - 12:05", "Istirahat", "-"),
        ("12:05 - 12:50", "Bahasa Inggris", "Bu Lina")
    ],
    "rabu": [
        ("07:00 - 08:00", "Bahasa Inggris", "Bu Lina"),
        ("08:00 - 09:40", "Matematika", "Bu Sari"),
        ("09:40 - 10:05", "Istirahat", "-"),
        ("10:05 - 11:35", "Seni Budaya", "Pak Andi"),
        ("11:35 - 12:05", "Istirahat", "-"),
        ("12:05 - 12:50", "PPKN", "Pak Dimas"),
    ],
    "kamis": [
        ("07:00 - 08:00", "IPA", "Pak Rudi"),
        ("08:00 - 09:40", "Bahasa Indonesia", "Bu Anita"),
        ("09:40 - 10:05", "Istirahat", "-"),
        ("10:05 - 11:35", "Prakarya", "Bu Nita"),
        ("11:35 - 12:05", "Istirahat", "-"),
        ("12:05 - 12:50", "BK", "Bu Ika")
    ],
    "jumat": [
        ("07:00 - 07:40", "Senam Pagi", "-"),
        ("07:40 - 08:30", "IPS", "Bu Ayu"),
        ("08:30 - 09:00", "Istirahat", "-"),
        ("09:00 - 10:50", "Bahasa Jawa", "Pak Arif")
    ]
}

# ============================================
#                 JADWAL PIKET
# ============================================

jadwal_piket = {
    "senin": ["Sophia", "Charlotte", "Eva", "Harfer"],
    "selasa": ["Amelia", "Emily", "Adelline", "Arcen"],
    "rabu": ["Arfan", "Gawin", "Ethan", "Isabella"],
    "kamis": ["Dominic", "Rose", "Lainey", "Neona"],
    "jumat": ["Guinzly", "Zeta", "Asavella", "Luke"]
}

# ============================================
#                FUNGSI MENU
# ============================================

def lihat_jadwal_pelajaran():
    hari = input("\nMasukkan hari (senin-jumat): ").lower()
    if hari not in jadwal_pelajaran:
        print("❌ Jadwal hari tersebut tidak ditemukan.\n")
        return

    print(f"\n=== Jadwal Pelajaran Hari {hari.capitalize()} ===")
    for jam, mapel, guru in jadwal_pelajaran[hari]:
        print(f"{jam} | {mapel} | Guru: {guru}")
    print()


def lihat_jadwal_piket():
    hari = input("\nMasukkan hari (senin-jumat): ").lower()
    if hari not in jadwal_piket:
        print("❌ Jadwal hari tersebut tidak ditemukan.\n")
        return
    
    print(f"\n=== Jadwal Piket Hari {hari.capitalize()} ===")
    for nama in jadwal_piket[hari]:
        print(f"- {nama}")
    print()


def lihat_jadwal_pelajaran_mingguan():
    print("\n=== JADWAL PELAJARAN MINGGUAN ===")
    for hari, kegiatan in jadwal_pelajaran.items():
        print(f"\n--- {hari.capitalize()} ---")
        for jam, mapel, guru in kegiatan:
            print(f"{jam} | {mapel} | {guru}")
    print()


def lihat_jadwal_piket_mingguan():
    print("\n=== JADWAL PIKET MINGGUAN ===")
    for hari, nama_siswa in jadwal_piket.items():
        print(f"\n--- {hari.capitalize()} ---")
        for nama in nama_siswa:
            print(f"- {nama}")
    print()


def cari_mata_pelajaran():
    mapel_dicari = input("\nMasukkan nama mata pelajaran: ").lower()
    found = False

    print(f"\n=== Mata Pelajaran '{mapel_dicari.capitalize()}' Ada Pada ===")
    for hari, kegiatan in jadwal_pelajaran.items():
        for _, mapel, _ in kegiatan:
            if mapel.lower() == mapel_dicari:
                print(f"- {hari.capitalize()}")
                found = True

    if not found:
        print("❌ Mata pelajaran tidak ditemukan.")
    print()


def cari_guru():
    guru_dicari = input("\nMasukkan nama guru: ").lower()
    found = False

    print(f"\n=== Guru '{guru_dicari.capitalize()}' Mengajar Pada ===")
    for hari, kegiatan in jadwal_pelajaran.items():
        for jam, mapel, guru in kegiatan:
            if guru.lower() == guru_dicari:
                print(f"- {hari.capitalize()} | {jam} | {mapel}")
                found = True

    if not found:
        print("❌ Nama guru tidak ditemukan.")
    print()


# ============================================
#                 MENU UTAMA
# ============================================

while True:
    print("\n========= MENU JADWAL PELAJARAN DAN PIKET =========")
    print("1. Lihat Jadwal Pelajaran Hari Tertentu")
    print("2. Lihat Jadwal Piket Hari Tertentu")
    print("3. Lihat Jadwal Pelajaran Mingguan")
    print("4. Lihat Jadwal Piket Mingguan")
    print("5. Cari Mata Pelajaran → Hari Apa Saja")
    print("6. Cari Guru → Mengajar Kapan")
    print("7. Keluar")

    pilihan = input("Pilih menu (1-7): ")

    if pilihan == "1":
        lihat_jadwal_pelajaran()
    elif pilihan == "2":
        lihat_jadwal_piket()
    elif pilihan == "3":
        lihat_jadwal_pelajaran_mingguan()
    elif pilihan == "4":
        lihat_jadwal_piket_mingguan()
    elif pilihan == "5":
        cari_mata_pelajaran()
    elif pilihan == "6":
        cari_guru()
    elif pilihan == "7":
        print("Terima kasih! Program selesai.")
        break
    else:
        print("❌ Pilihan tidak valid, coba lagi.\n")
