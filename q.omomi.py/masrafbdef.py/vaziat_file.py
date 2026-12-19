


def vaziat_bargh(masraf):
    jam = 0
    for i in range(len(masraf)):
        print("Mah", i + 1, ":", masraf[i])
        jam = jam + masraf[i]
    print("Jam kol:", jam)