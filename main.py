from konversi_ipk import hitung_ipk

# Input jumlah mahasiswa
while True:
    try:
        jumlah_mahasiswa = int(input("Masukkan jumlah mahasiswa: "))
        if jumlah_mahasiswa <= 0:
            print("Error: Jumlah mahasiswa harus lebih dari 0!")
            continue
        break
    except ValueError:
        print("Error: Masukkan angka yang valid!")

daftar_ipk = []

for i in range(jumlah_mahasiswa):
    print(f"\n=== Mahasiswa ke-{i+1} ===")

    nama = input("Nama mahasiswa: ")

    # Input jumlah mata kuliah
    while True:
        try:
            jumlah_mk = int(input("Jumlah mata kuliah: "))
            if jumlah_mk <= 0:
                print("Error: Jumlah mata kuliah harus lebih dari 0!")
                continue
            break
        except ValueError:
            print("Error: Masukkan angka yang valid!")

    data_mk = []

    for j in range(jumlah_mk):
        print(f"\nMata Kuliah {j+1}")

        nama_mk = input("Nama mata kuliah: ")

        # Input SKS
        while True:
            try:
                sks = int(input("SKS: "))
                if sks <= 0:
                    print("Error: SKS harus lebih dari 0!")
                    continue
                break
            except ValueError:
                print("Error: SKS harus berupa angka!")

        # Input Nilai
        while True:
            nilai = input("Nilai (A/B/C/D/E): ").upper()

            if nilai not in ["A", "B", "C", "D", "E"]:
                print("Error: Nilai hanya boleh A, B, C, D, atau E!")
            else:
                break

        data_mk.append({
            "nama_mk": nama_mk,
            "sks": sks,
            "nilai": nilai
        })

    ipk = hitung_ipk(data_mk)
    daftar_ipk.append(ipk)

    print(f"\nIPK {nama} = {ipk:.2f}")

# Menampilkan hasil akhir
print("\n===== HASIL AKHIR =====")

for i, ipk in enumerate(daftar_ipk, start=1):
    print(f"Mahasiswa ke-{i} : {ipk:.2f}")

rata_rata = sum(daftar_ipk) / len(daftar_ipk)
print(f"Rata-rata IPK kelas = {rata_rata:.2f}")