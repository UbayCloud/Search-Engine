from engine.cosine import df_cosine, idf_cosine, score_cosine
from engine.funtions import  bubble_sort, header, length, proses_input_user, proses_data_berita, display_result
from engine.bm25 import df_bm25, scoreBM25
from database.berita import berita
from engine.preprocessing import case_folding



while True:
    # tampilan awal
    header()

    # inputan user
    query = proses_input_user()
    print()

    # proses data berita
    data = proses_data_berita()

# =================================================================================

    # cosine similarity
    
    print("\n" + "="*50)
    print("         HASIL SKORING COSINE SIMILARITY")
    print("="*50)

    # proses mencari relevansi berita
    df = df_cosine()
    idf = idf_cosine(df)

    cosine = []
    for i in range(length(berita)):
        cosine += [score_cosine(query, data[i], idf)]

    # mengurutkan hasil
    rangking = bubble_sort(cosine)
    
    # menampilkan hasil
    display_result(rangking)

# =================================================================================

    # bm25
    print("\n" + "="*50)
    print("                HASIL SKORING BM25")
    print("="*50)

    # proses mencari relevansi berita
    df = df_bm25(query, data)

    bm25 = []
    for i in range(length(berita)):
        bm25 += [scoreBM25(query, data[i], df)]
    
    # mengurutkan hasil
    rangking = bubble_sort(bm25)

    # menampilkan hasil
    display_result(rangking)

# =================================================================================

    # kondisi lanjut or no
    print('Apakah ada yang mau ditanyakan lagi?')
    print("Lanjut cari lagi kah bang? (y/n)")

    kondisi = input()
    if case_folding(kondisi) == 'n':
        break