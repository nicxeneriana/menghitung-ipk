# ipk_modul.py

def konversi_nilai(nilai):
    nilai = nilai.upper()

    nilai_dict = {
        "A": 4,
        "B": 3,
        "C": 2,
        "D": 1,
        "E": 0
    }

    return nilai_dict.get(nilai, -1)


def hitung_ipk(data_mk):
    total_bobot = 0
    total_sks = 0

    for mk in data_mk:
        bobot = konversi_nilai(mk["nilai"])

        total_bobot += bobot * mk["sks"]
        total_sks += mk["sks"]

    return total_bobot / total_sks