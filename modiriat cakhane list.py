


mojudi_anbar = 0
hazine_har_mahsul = 50000
gheymat_har_mahsul = 80000

# List tu dar tu-ye tarakonesha: [no', tedad, mablagh]
tolidha = []
forushha = []

while True:
    print("Mojudi-ye anbar:", mojudi_anbar)
    menu=("1.tolid mahsool,2.foroshe mahsol ,3.barsi mojodi anbar ,4.mohasebe dar amad 5.mohasebe hazine tolid 6.gozaresh rozaneh: ")

    match menu:
        case "1":
            t = input("Tedad-e tolid: ").strip()
            if t.isdigit() and int(t) > 0:
                tedad = int(t)
                hazine_in_bar = tedad * hazine_har_mahsul
                mojudi_anbar = mojudi_anbar + tedad
                tolidha.append([tedad, hazine_in_bar])
                print("Tolid sabt shod. Mojudi-ye anbar:", mojudi_anbar)
            else:
                print("Tedad mo'tabar nist.")

        case "2":
            t = input("Tedad-e forush: ").strip()
            if t.isdigit() and int(t) > 0:
                tedad = int(t)
                if tedad <= mojudi_anbar:
                    daramed_in_bar = tedad * gheymat_har_mahsul
                    mojudi_anbar = mojudi_anbar - tedad
                    forushha.append([tedad, daramed_in_bar])
                    print("Forush sabt shod. Mojudi-ye anbar:", mojudi_anbar)
                else:
                    print("Mojudi-ye anbar kafi nist (bishtar az mojudi).")
            else:
                print("Tedad mo'tabar nist.")

        case "3":
            tedad_tolid_kol = []
            for x in tolidha:
                tedad_tolid_kol.append(x[0])

            tedad_forush_kol = []
            for x in forushha:
                tedad_forush_kol.append(x[0])

            print("Mojudi-ye feli-ye anbar:", mojudi_anbar)
            print("Kol-e tolid-shode:", sum(tedad_tolid_kol), "| Kol-e furukhte-shode:", sum(tedad_forush_kol))

        case "4":
            daramedha = []
            for x in forushha:
                daramedha.append(x[1])
            print("Daramad-e kol:", sum(daramedha), "toman")

        case "5":
            hazineha = []
            for x in tolidha:
                hazineha.append(x[1])
            print("Hazine-ye tolid-e kol:", sum(hazineha), "toman")

        case "6":
            daramedha = []
            for x in forushha:
                daramedha.append(x[1])

            hazineha = []
            for x in tolidha:
                hazineha.append(x[1])

            kol_daramed = sum(daramedha)
            kol_hazine = sum(hazineha)
            sud_ya_zian = kol_daramed - kol_hazine

            print("Kol-e daramad:", kol_daramed, "| Kol-e hazine:", kol_hazine)
            if sud_ya_zian > 0:
                print("Vaz'iyat: Sud | Meghdar:", sud_ya_zian)
            else:
                if sud_ya_zian < 0:
                    print("Vaz'iyat: Zian | Meghdar:", sud_ya_zian)
                else:
                    print("Vaz'iyat: Sar-be-sar (0)")

            gozaresh_haftegi = []
            for ruz in range(1, 8):
                gozaresh_haftegi.append(["Ruz " + str(ruz), mojudi_anbar, sud_ya_zian])

            print("Gozaresh-e 7 ruz:")
            for g in gozaresh_haftegi:
                print(g[0], "| Mojudi:", g[1], "| Sud/Zian:", g[2])

        case "7":
            print("Khoruj.")
            break

        case _:
            print("Gozine eshtebah ast.")