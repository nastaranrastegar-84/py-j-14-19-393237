

def mohasebe_takhfif(tedad_adi, tedad_vip, jam_kol):
    kol_bilit = tedad_adi + tedad_vip
    takhfif = 0
    if kol_bilit > 5:
        takhfif = jam_kol * 15 // 100
    nahaei = jam_kol - takhfif
    print("Takhfif:", takhfif, "Nahaei:", nahaei)
    return takhfif, nahaei