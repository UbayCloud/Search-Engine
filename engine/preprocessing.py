from database.stopwords import stopword as lst_kata_stopword

# Fungsi konversi menjadi huruf kecil
def case_folding(query): 
    ALPHABET  = ('A','B','C','D','E','F','G', 'H', 'I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z')
    alphabet = ('a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z')
    
    hasil = ""
   
    for i in query:
        if i in ALPHABET: # Jika hasil perulangan ada di variabel huruf besar maka:
            for k in range(26): # Perulangan untuk mengakses variabel ALPHABET menggunakan index
                if i == ALPHABET[k]: # Jika i itu sama dengan HURUF BESAR maka: 
                    hasil= hasil + alphabet[k] # ganti dengan huruf kecil lalu tambahkan ke hasil
        else:
            hasil = hasil + i # jika huruf kecil maka langsung tambahkan ke variabel hasil

    return hasil

# Fungsi menghilang karakter selain huruf
def terlarang(kalimat):
    data = [
    ".", ",", "!", "?", ";", ":", "'", '"',
    "(", ")", "[", "]", "{", "}",
    "-", "_", "/", "\\", "|",
    "@", "#", "$", "%", "^", "&",
    "*", "+", "=", "~", "`",
    "<", ">", "\n", "\t"]

    hasil = ""

    for karakter in kalimat:
        simbol_ketemu = False
        for simbol in data : #jika karakter ditemukan dalam daftar simbol terlarang
            if karakter == simbol:
                simbol_ketemu = True
                break 
        if simbol_ketemu == False: #jika karakter tidak ditemukan dalam daftar simbol terlarang
            hasil = hasil + karakter #karakter ditambahkan ke hasil

    return hasil

# Menghilangkan kata yang kurang membantu hasil pencarian
def stopwords(kalimat):
    data = [
    "yang", "dan", "di", "ke", "dari", "ini", "itu",
    "dengan", "untuk", "pada", "dalam", "oleh", "karena",
    "sebagai", "adalah", "akan", "telah", "sudah", "belum",
    "dapat", "bisa", "juga", "atau", "tetapi", "namun",
    "agar", "hingga", "sampai", "serta", "antara",
    "setelah", "sebelum", "ketika", "saat", "jika",
    "maka", "bagi", "para", "lebih", "sangat", "hanya",
    "masih", "lagi", "pun", "tidak", "bukan", "ada",
    "jadi", "yakni", "yaitu", "tersebut", "setiap",
    "beberapa", "semua", "seluruh", "suatu", "sebuah",
    "menjadi", "terhadap", "melalui", "menurut", "sejak",
    "sejumlah", "sekitar", "termasuk", "resmi", "guna",
    "mencatat", "menyebutkan", "melaporkan"]

    hasil_kata = []

    for token in kalimat:
        stopword_ditemukan = False

        for kata in lst_kata_stopword: #jika token ditemukan dalam daftar kata stopword
            if token == kata:
                stopword_ditemukan = True
                break

        if stopword_ditemukan == False: #jika token tidak ditemukan dalam daftar kata stopword
            hasil_kata = hasil_kata + [token] #maka token ditambahkan ke hasil_kata

    return hasil_kata

# pecah kata menjadi kata (berdasarkan spasi)
def tokenisasi(kalimat):
    token = []
    sementara = ""
    
    kalimat_awal = kalimat + " "
    
    for karakter in kalimat_awal:
        if karakter != " ": #jika karakter bukan spasi
            sementara = sementara + karakter #maka karakter ditambahkan ke variabel sementara
        else: #jika karakter adalah spasi
            if sementara != "": #jika variabel sementara tidak kosong
                token =  token +[sementara] #maka variabel sementara ditambahkan ke variabel token
                sementara = "" #variabel sementara dikosongkan untuk menampung kata berikutnya
                
    return token