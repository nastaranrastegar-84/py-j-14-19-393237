


from nerkh_file import gir_nerkh
from tabdil_file import tabdil_arz
from karmozd_file import neshan_karmozd

arz = ""
nerkh = 0
mablagh = 0
karmozd = 0
nahaei = 0

while True:
    menu = input("1.nerkh va tabdil 2.karmozd 3.exit:")

    match menu:
        case "1":
            arz, nerkh = gir_nerkh()
            mablagh, karmozd, nahaei = tabdil_arz(arz, nerkh)
        case "2":
            neshan_karmozd(mablagh, karmozd, nahaei)
        case "3":
            break
        case _:
            print("Ghabool nist")