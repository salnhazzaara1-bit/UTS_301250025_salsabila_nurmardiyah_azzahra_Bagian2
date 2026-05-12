import os
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

clear()


def pangkat_rekursif(basis, eksponen):
    #Fungsi untuk menghitung perpangkatan secara rekursif basis ^ eksponen
    # Base Case digunakan supaya program berhenti
    # Jika pangkat 0 maka hasilnya pasti 1 baris Ini mencegah fungsi berjalan selamanya.
    if eksponen == 0:
        return 1
    # Jika pangkat 1, hasilnya adalah angka itu sendiri
    elif eksponen == 1:
        return basis
    # Recursive Case:
    # Mengalikan 'basis' dengan fungsi itu sendiri, tapi 'eksponen' dikurangi 1.
    else:
        return basis * pangkat_rekursif(basis, eksponen - 1)

# mangubah input yang awalnya string menjadi integer dupaya bisa dihitung
angka = int(input("masukan angka: "))
pangkat = int(input("masukan pangkatnya "))

# memangggi fungsi nya dan menyimpan hasil hitungan akhirnya
hasil = pangkat_rekursif(angka, pangkat)
# [str(angka)] * pangkat : Membuat list angka sebanyak jumlah pangkat, misal: ['2', '2', '2']
# " x ".join(...) : Menggabungkan list tadi dengan teks ' x ', menjadi: "2 x 2 x 2"
perkalian_str = " x ".join([str(angka)] * pangkat)
#output akhir nya
print(f"{angka} pangkat {pangkat} = {perkalian_str} = {hasil}")


