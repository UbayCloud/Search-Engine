from engine.funtions import length, ln, proses_data_berita
from database.berita import berita


# Fungsi akar pangkat 2 (vektor)
def akar_pangkat2(angka):
    if angka < 0:
        return 0 #mengembalikan 0 jika angka negatif
    return angka ** 0.5 #mengembalikan akar pangkat 2 dari angka jika angka positif

# Fungsi menghitung frekuensi kata dalam dokumen
def tf_cosine(data):
    result = {}

    for item in data: #mengambil setiap kata dalam data
        if item in result: # Menambahkan 1 jika key sudah ada didalam dictionary
            result[item] += 1
        else:
            result[item] = 1 # Menambahkan key dan memberikan nilai awal 1

    return result

# Menghitung DF (Document Frequency) untuk Cosine
def df_cosine(): 
    result = {}
    data = proses_data_berita() # Mengambil seluruh token berita

    for item in data: #item dalam 1 berita 
        kata_ditemukan = []

        for token in item['token']:
            if token not in kata_ditemukan: # menambahkan token jika belum ada
                kata_ditemukan += [token] #menambahkan token ke list kata_ditemukan

        for kata in kata_ditemukan: #mengambil setiap kata yang ditemukan
            if kata in result:
                result[kata] += 1 #menambahkan 1 ke value jika key nya sudah ada di dictionary
            else:
                result[kata] = 1 #menambahkan key dan memberikan nilai awal 1 jika key nya belum ada di dictionary

    return result

# Menghitung IDF Cosine
def idf_cosine(df):
    result = {}
    n = length(berita) #menyimpan banyaknya berita ke dalam variabel n
    for i in df: #mengambil key dari dictionary df
        if df[i] == 0: #jika kata tersebut tidak muncul dalam dokumen
            result[i] = 0 #mengembalikan nilai 0 jika kata tersebut tidak muncul dalam dokumen
        else:
            result[i] = ln(n / df[i]) #menghitung idf dari kata tersebut jika kata tersebut muncul dalam dokumen
    return result

# Menghitung Magnitude dari sebuah vektor
def magnitude(vektor):
    jumlah = 0
    for i in vektor: #pengambilan setiap key dalam vektor
        jumlah += vektor[i] ** 2 #menghitung kuadrat dari setiap value dalam vektor dan menambahkan ke variabel jumlah
    return akar_pangkat2(jumlah) #mengembalikan akar pangkat 2 dari jumlah kuadrat value dalam vektor

# Menghitung Skor Cosine per Dokumen
def score_cosine(query, dokumen, idf):
    result = {}

    tf_query = tf_cosine(query)
    tf_dokumen = tf_cosine(dokumen['token'])

    vektor_q = {} #untuk menyimpan bobot final dari query
    vektor_d = {} #untuk menyimpan bobot final dari dokumen

    # Membentuk vektor TF-IDF query
    for i in tf_query:
        if i in idf:
            vektor_q[i] = tf_query[i] * idf[i] #menghitung bobot tf-idf dari setiap kata dalam query dan menyimpannya ke dalam vektor_q

    # Membentuk vektor TF-IDF seluruh kata dokumen
    for i in tf_dokumen:
        vektor_d[i] = tf_dokumen[i] * idf[i] #menghitung bobot tf-idf dari setiap kata dalam dokumen dan menyimpannya ke dalam vektor_d

    # Dot product Q . D (gabungan)
    dot_product = 0
    for i in vektor_q:
        if i in vektor_d: #jika kata dalam query ada dalam dokumen
            dot_product += vektor_q[i] * vektor_d[i] #menghitung dot product dari query dan dokumen dengan mengalikan bobot tf-idf dari setiap kata dalam query dan dokumen dan menambahkan ke variabel dot_product

    # Magnitude
    mag_q = magnitude(vektor_q) #menghitung panjang vektor query
    mag_d = magnitude(vektor_d) #menghitung panjang vektor dokumen

    skor = 0
    if mag_q != 0 and mag_d != 0: #jika panjang vektor query dan dokumen tidak sama dengan 0
        skor = dot_product / (mag_q * mag_d) #menghitung skor cosine similarity dengan membagi dot product dengan hasil perkalian panjang vektor query dan dokumen

    result['id'] = dokumen['id']
    result['score'] = skor

    return result