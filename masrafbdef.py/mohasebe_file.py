


def mohasebe_hazine(masraf):
    jam = 0
    for m in masraf:
        jam = jam + m

    nerkh = 500
    if jam >= 100:
        nerkh = 1000
    if jam > 300:
        nerkh = 1500

    hazine = jam * nerkh
    print("Jam:", jam, "Hazine:", hazine)
    return hazine