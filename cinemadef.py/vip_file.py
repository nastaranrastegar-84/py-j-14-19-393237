



def kharid_vip(tedad_vip, jam_kol):
    tedad = int(input("Tedad bilit VIP: "))
    tedad_vip = tedad_vip + tedad
    jam_kol = jam_kol + (tedad * 200000)
    return tedad_vip, jam_kol