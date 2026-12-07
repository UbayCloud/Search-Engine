import os
from database.berita import berita
from engine.preprocessing import case_folding, terlarang, stopwords, tokenisasi


# menghitung logaritma natural basis (e) dengan metode deret Taylor 
def ln(x):
    z = (x - 1) / (x + 1) #rumus ln(x) = 2 * (z + z^3/3 + z^5/5 + z^7/7 + ... 
    result = z
    
    for i in range(3,102): 
        if i % 2 == 1: #hanya menghitung suku ganjil
            result += (z**i) / i #menghitung suku ganjil

    result *= 2 #mengalikan hasil dengan 2
    return result
 
# Menghitung panjang string atau panjang list
def length(x): #banyaknya elemen dalam list
    result = 0

    for i in x: 
        result += 1

    return result

# tahap praproses (preprocessing) data
def preprocessing(query):
    huruf_kecil = case_folding(query)
    karakter_terlarang = terlarang(huruf_kecil)
    token = tokenisasi(karakter_terlarang)
    kata_stopword = stopwords(token)

    return kata_stopword

# header program utama
def header():
    os.system("cls")

    lebar = 50

    print("\033[92m")
    print("╔" + "═" * (lebar - 2) + "╗")
    print("║" + "TheSee".center(lebar - 2) + "║")
    print("║" + "INDONESIAN DISASTER NEWS SEARCH".center(lebar - 2) + "║")
    print("╚" + "═" * (lebar - 2) + "╝")

    print("© ubay x lyra".center(lebar))
    print()
    print("Jangan cari yang gak ada".center(lebar))
    print()


# proses inputan user
def proses_input_user():
    search = input("Ask Google Buatan Kami😁😁 \n")
    return preprocessing(search)

# proses pengolahan berita
def proses_data_berita():
    lst = []
    for i in berita:
        token = {
            'id': i['id'], # ID berita
            'token': preprocessing(i['isi']) # Tokenized isi berita
        }
        lst += [token] # Menambahkan token ke list
    
    return lst

# pengurutan berita (tertinggi ke terendah)
def bubble_sort(lst):
    data = lst
    p = length(data) #jumlah data

    for i in range(p-1): #mengurutkan data(kanan ke kiri)
        ok = True
        for j in range(p-1-i): #mengurutkan data(kanan ke kiri)
            if data[j]['score'] < data[j + 1]['score']: #jika score data[j] lebih kecil dari score data[j+1]
                data[j], data[j + 1] = data[j + 1], data[j] #menukar posisi data[j] dan data[j+1]
                ok = False
        if ok:
            break 
    return data

# menampilkan hasil ke layar
def display_result(lst):
    no_hasil = 0
    
    for i in range(3): #menampilkan 3 hasil teratas
        id = lst[i]['id'] 
        if lst[i]['score'] > 0: #jika score lebih besar dari 0 maka tampilkan hasil
            print(f"id: {berita[id - 1]['id']}") # Menampilkan ID berita
            print(f"Judul: {berita[id - 1]['judul']}") # Menampilkan Judul berita
            print(f"isi: {berita[id - 1]['isi']}") # Menampilkan isi berita
            print(f"Tanggal: {berita[id - 1]['tanggal']}") # Menampilkan tanggal berita
            print(f"Link: {berita[id - 1]['url']}") # Menampilkan link berita
            print(f"Score: {lst[i]['score']}") # Menampilkan score berita
            print()
            print()
        else:
            no_hasil += 1 #jika score lebih kecil dari 0 maka tidak ada hasil

    if no_hasil == 3: #jika tidak ada hasil maka tampilkan pesan print
        print(f"{'Tidak Ada Hasil':^40}")
        print()
        print()