



from nomre_file import giri_nomre
from miangin_file import mohasebe_miangin
from vaziat_file import neshan_vaziat

riazi = 0
zist = 0
shimi = 0
fizik = 0
miangin = 0

while True:
    menu = input("1.sabt nomre 2.miangin 3.vaziat 4.exit:")

    match menu:
        case "1":
            riazi, zist, shimi, fizik = giri_nomre()
            miangin = mohasebe_miangin(riazi, zist, shimi, fizik)
            neshan_vaziat(miangin)
        case "2":
            miangin = mohasebe_miangin(riazi, zist, shimi, fizik)
        case "3":
            neshan_vaziat(miangin)
        case "4":
            print("movafagh bashin")
            break
        case _:
            print("Ghabool nist")