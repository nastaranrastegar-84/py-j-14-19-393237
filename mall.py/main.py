



from show_kala import show_kala
from kharid import kharid
from sabad import sabad
from pool import pool_neshan

kala = ["keyboard", "mouse", "headphone"]
gheymat = [220000, 140000, 350000]
mojodi = [5, 8, 3]

sabad_kala = []
sabad_tedad = []
pool = 500000

while True:
    print("1. Show kala")
    print("2. Kharid")
    print("3. Sabad")
    print("4. Pool")
    print("5. Exit")

    gozine = input("Gozine: ")

    match gozine:
        case "1":
            show_kala(kala, gheymat, mojodi)
        case "2":
            pool = kharid(kala, gheymat, mojodi, sabad_kala, sabad_tedad, pool)
        case "3":
            sabad(sabad_kala, sabad_tedad)
        case "4":
            pool_neshan(pool)
        case "5":
            break