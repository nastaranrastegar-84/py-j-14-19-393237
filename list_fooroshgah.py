




mojudi_kif_pul = 500000

nam_mahsulat = ["sib", "moz", "shir", "nan", "panir"]
gheymat_mahsulat = [40000, 60000, 50000, 20000, 90000]

sabad_nam = []
sabad_tedad = []
sabad_gheymat = []

while True:
    mnue=("1.naamyesh mahsoalt 2.kharid mahsool 3.namayesh sabad karid 4.namayesh moojodi kif 5.exit:")

    match mnue:
        case "1":
            for shomare in range(len(nam_mahsulat)):
                print(nam_mahsulat[shomare], "-", gheymat_mahsulat[shomare], "toman")

        case "2":
            nam = input("Nam-e mahsul: ").strip().lower()
            if nam.isalpha():
                jaygah = None
                for shomare in range(len(nam_mahsulat)):
                    if nam_mahsulat[shomare] == nam:
                        jaygah = shomare

                if jaygah is None:
                    print("Mahsul yaft nashod.")
                else:
                    tedad_str = input("Tedad: ").strip()
                    if tedad_str.isdigit():
                        tedad = int(tedad_str)
                        gheymat_kol = gheymat_mahsulat[jaygah] * tedad
                        if mojudi_kif_pul >= gheymat_kol:
                            mojudi_kif_pul = mojudi_kif_pul - gheymat_kol
                            sabad_nam.append(nam_mahsulat[jaygah])
                            sabad_tedad.append(tedad)
                            sabad_gheymat.append(gheymat_kol)
                            print("Kharid anjam shod.")
                        else:
                            print("Mojudi kafi nist.")
                    else:
                        print("Tedad bayad adad bashad.")
            else:
                print("Nam bayad horuf bashad.")

        case "3":
            if len(sabad_nam) == 0:
                print("Sabad khali ast.")
            else:
                for shomare in range(len(sabad_nam)):
                    print(sabad_nam[shomare], "- Tedad:", sabad_tedad[shomare])
                print("Jam-e kol:", sum(sabad_gheymat), "toman")

        case "4":
            print("Mojudi-ye kif-e pul:", mojudi_kif_pul, "toman")

        case "5":
            print("Khoruj.")
            break

        case _:
            print("Gozine na-mo'tabar ast.")