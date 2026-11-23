from engine.funtions import length, ln, proses_data_berita
from database.berita import berita

# rata_rata panjang dokumen
def avgdl():
    result = []
    data = proses_data_berita()
        
    for l in range(length(data)):
        result += [length(data[l]['token'])]

    jumlah = 0
    panjang = length(result)

    for i in result:
        jumlah += i

    return jumlah / panjang

def tf_bm25(query, token):
    result = {}

    for item in query:
        result[item] = 0
        for i in token:
            if item == i:
                result[item] += 1

    return result

# menghitung dokumen yang mengandung suatu kata / df
def df_bm25(query, token):
    result = {}

    for item in query: 
        result[item] = 0 # Menambahkan key kedalam dictionary dengan value awal 0
        for i in token:
            if item in i['token']: # Lalu menambahkan 1 ke value jika key nya ada di berita
                result[item] += 1

    return result


def idf_bm25(df):
    result = {}

    for i in df:
        if df[i] != 0:
            result[i] = ln(1 + ((length(berita) - df[i] + 0.5) / (df[i] + 0.5)))

    return result

rata_rata_panjang_dokumen = avgdl() 
def scoreBM25(query, dokumen, df):
    result = {}

    k1 = 1.2
    b = 0.75
    K = k1 * ( 1 - b + b *  length(dokumen['token']) / rata_rata_panjang_dokumen )
    tf = tf_bm25(query, dokumen["token"])
    idf = idf_bm25(df)

    score = 0
    for i in idf:
        score += idf[i] * ( tf[i] * (k1 + 1) ) / ( tf[i] + K )
        
    result['id'] = dokumen['id']
    result['score'] = score

    return result