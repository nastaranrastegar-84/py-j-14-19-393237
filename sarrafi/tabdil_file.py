


def tabdil_arz(arz, nerkh):
    if nerkh <= 0:
        print("Avval nerkh motabar vared konid.")
        return 0, 0, 0

    meghdar = float(input("Meghdar arz: "))
    if meghdar <= 0:
        print("Meghdar bayad bozorgtar az 0 bashad.")
        return 0, 0, 0

    mablagh = meghdar * nerkh
    saghf = 300000000

    if mablagh > saghf:
        print("Saghf 300 milion toman ast. Tabdil anjam nemishavad.")
        return 0, 0, 0

    darsad = 2
    karmozd = mablagh * darsad / 100
    nahaei = mablagh - karmozd
    print("Arz:", arz, "Mablagh:", mablagh, "Karmozd:", karmozd, "Nahaei:", nahaei)
    return mablagh, karmozd, nahaei