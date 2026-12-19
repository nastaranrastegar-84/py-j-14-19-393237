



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
    menu=("1.show kala 2.kharid 3.sabad 4.pool 5.exit:")

    match menu:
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