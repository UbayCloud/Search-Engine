
def invertedIndex(dokumen):
    result = {}

    for i in dokumen:
        no = i['id']
        token = i['token']

        for t in token:
            if t not in result:
                result[t] = [no]
            else:
                if no not in result[t]:
                    result[t] += [no]

    return result


def get_candidates(query, index):
    kandidat = []

    for q in query:
        if q in index:
            for no in index[q]:
                if no not in kandidat:
                    kandidat += [no]

    return kandidat


def get_candidate_documents(kandidat, dokumen):
    hasil = []

    for data in dokumen:
        if data['id'] in kandidat:
            hasil += [data]

    return hasil

