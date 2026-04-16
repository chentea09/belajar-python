tugas_list = []

while True:
    print("\n=== Aplikasi Manajemen Tugas Mahasiswa ===")
    print("1. Tambah tugas")
    print("2. Lihat tugas")
    print("3. Tandai tugas selesai")
    print("4. Hapus tugas")
    print("5. Lihat tugas belum selesai")
    print("6. Keluar")

    pilihan = input("Pilih menu: ")

    # 1. Tambah tugas
    if pilihan == "1":
        nama_tugas = input("Masukkan nama tugas: ")
        deadline = input("Masukkan deadline tugas: ")
        prioritas = input("Masukkan prioritas (Tinggi/Sedang/Rendah): ")

        tugas = {
            "nama": nama_tugas,
            "deadline": deadline,
            "prioritas": prioritas,
            "status": "Belum selesai"
        }

        tugas_list.append(tugas)
        print("Tugas berhasil ditambahkan.")

    # 2. Lihat tugas
    elif pilihan == "2":
        if len(tugas_list) == 0:
            print("Belum ada tugas.")
        else:
            print("\nDaftar Tugas:")
            for i, tugas in enumerate(tugas_list, start=1):
                print(f"{i}. {tugas['nama']} | Deadline: {tugas['deadline']} | Prioritas: {tugas['prioritas']} | Status: {tugas['status']}")

    # 3. Tandai selesai
    elif pilihan == "3":
        if len(tugas_list) == 0:
            print("Belum ada tugas.")
        else:
            for i, tugas in enumerate(tugas_list, start=1):
                print(f"{i}. {tugas['nama']} | Status: {tugas['status']}")

            nomor = int(input("Masukkan nomor tugas yang selesai: "))
            if 1 <= nomor <= len(tugas_list):
                tugas_list[nomor - 1]["status"] = "Selesai"
                print("Tugas ditandai selesai.")
            else:
                print("Nomor tidak valid.")

    # 4. Hapus tugas
    elif pilihan == "4":
        if len(tugas_list) == 0:
            print("Belum ada tugas.")
        else:
            for i, tugas in enumerate(tugas_list, start=1):
                print(f"{i}. {tugas['nama']}")

            nomor = int(input("Masukkan nomor tugas yang ingin dihapus: "))
            if 1 <= nomor <= len(tugas_list):
                tugas_list.pop(nomor - 1)
                print("Tugas berhasil dihapus.")
            else:
                print("Nomor tidak valid.")

    # 5. Filter belum selesai
        belum_selesai = [t for t in tugas_list if t["status"] == "Belum selesai"]

        if len(belum_selesai) == 0:
            print("Tidak ada tugas yang belum selesai.")
        else:
            print("\nTugas Belum Selesai:")
            for i, tugas in enumerate(belum_selesai, start=1):
                print(f"{i}. {tugas['nama']} | Deadline: {tugas['deadline']} | Prioritas: {tugas['prioritas']}")

    # 6. Keluar
    elif pilihan == "6":
        print("Terima kasih telah menggunakan aplikasi.")
        break

    else:
        print("Pilihan tidak valid.")