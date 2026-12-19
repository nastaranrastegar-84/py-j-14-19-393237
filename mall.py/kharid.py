


def kharid(kala, gheymat, mojodi, sabad_kala, sabad_tedad, pool):
    esm = input("Esm kala: ")
    tedad = int(input("Tedad: "))

    index = -1
    for i in range(len(kala)):
        if kala[i] == esm:
            index = i

    if index == -1:
        print("Nist")
        return pool

    if tedad > mojodi[index]:
        print("Kambood mojodi")
        return pool

    jam = gheymat[index] * tedad
    if jam > pool:
        print("Pool kafi nist")
        return pool

    pool = pool - jam
    mojodi[index] = mojodi[index] - tedad
    sabad_kala.append(kala[index])
    sabad_tedad.append(tedad)

    for i in range(len(sabad_kala)):
        print(sabad_kala[i], sabad_tedad[i])

    print("Pool alan:", pool)
    return pool