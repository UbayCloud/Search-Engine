from engine.funtions import length, ln, proses_data_berita
from database.berita import berita

# rata_rata panjang dokumen
def avgdl():
    result = []
    data = proses_data_berita() #semua berita yang sudah di tokenisasi
        
    for l in range(length(data)): #hitung panjang dokumen dari setiap berita
        result += [length(data[l]['token'])] #menambahkan antara panjang dokumen ke list result

    jumlah = 0
    panjang = length(result) #banyak angka dalam list result

    for i in result: #mengambil setiap angka dalam list result
        jumlah += i #menambahkan angka ke variabel jumlah

    return jumlah / panjang #menghitung rata-rata panjang dokumen

# menghitung frekuensi kata dalam dokumen
def tf_bm25(query, token):
    result = {}

    for item in query:
        result[item] = 0 # Menambahkan key kedalam dictionary dengan value awal 0
        for i in token:
            if item == i:
                result[item] += 1 # Menambahkan 1 ke value jika key nya ada di berita

    return result

# menghitung list kata yang muncul dalam keseluruhan dokumen
def df_bm25(query, token):
    result = {}

    for item in query: 
        result[item] = 0 # Menambahkan key kedalam dictionary dengan value awal 0
        for i in token:
            if item in i['token']: # Lalu menambahkan 1 ke value jika key nya ada di berita
                result[item] += 1

    return result

# menghitung idf dari setiap kata dalam query
def idf_bm25(df):
    result = {}

    for i in df: #mengambil setiap kata dalam query
        if df[i] != 0: #jika kata tersebut muncul dalam dokumen
            result[i] = ln(1 + ((length(berita) - df[i] + 0.5) / (df[i] + 0.5))) #menghitung idf dari kata tersebut

    return result

rata_rata_panjang_dokumen = avgdl() #menyimpan rata-rata panjang dokumen ke dalam variabel global
def scoreBM25(query, dokumen, df):
    result = {}

    k1 = 1.2 #batas atas dari tf dalam rumus BM25
    b = 0.75 #batas atas dari panjang dokumen dalam rumus BM25
    K = k1 * ( 1 - b + b *  length(dokumen['token']) / rata_rata_panjang_dokumen ) #rumus pembantu dalam rumus BM25
    tf = tf_bm25(query, dokumen["token"]) #menghitung tf dari setiap kata dalam query
    idf = idf_bm25(df) 

    score = 0
    for i in idf:#menghitung skor BM25 untuk setiap kata dalam query
        score += idf[i] * ( tf[i] * (k1 + 1) ) / ( tf[i] + K ) #rumus skor BM25
        
    result['id'] = dokumen['id']
    result['score'] = score

    return result