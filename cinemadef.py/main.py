



from adi_fie import kharid_adi
from vip_file import kharid_vip
from takhfif_file import mohasebe_takhfif
from faktor_file import namayesh_faktor

tedad_adi = 0
tedad_vip = 0
jam_kol = 0
takhfif = 0
nahaei = 0

while True:
    menu = input("1.adi 2.vip 3.takhfif 4.faktor 5.exit:")

    match menu:
        case "1":
            tedad_adi, jam_kol = kharid_adi(tedad_adi, jam_kol)
        case "2":
            tedad_vip, jam_kol = kharid_vip(tedad_vip, jam_kol)
        case "3":
            takhfif, nahaei = mohasebe_takhfif(tedad_adi, tedad_vip, jam_kol)
        case "4":
            namayesh_faktor(tedad_adi, tedad_vip, jam_kol, takhfif, nahaei)
        case "5":
            break