


def gir_nerkh():
    arz = input("Noe arz (dollar/euro): ")
    nerkh = float(input("Nerkh emrooz (toman): "))
    if nerkh <= 0:
        print("Nerkh bayad bozorgtar az 0 bashad.")
        return "", 0
    return arz, nerkh