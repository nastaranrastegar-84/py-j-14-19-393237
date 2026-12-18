


masrafha = []

while True:
    menu=("1.sabt masraf 2.mohasebe hazine 3.namayesh vazet masraf 4.exit:")

    match menu:
        case "1":
            tedad_mah = int(input("Chand mah ra sabt mikonid? ").strip())
            if tedad_mah > 0:
                for m in range(1, tedad_mah + 1):
                    v = int(input("Masraf-e mah " + str(m) + ": ").strip())
                    if v >= 0:
                        masrafha.append(v)
                    else:
                        print("Adad manfi mo'tabar nist, 0 sabt shod.")
                        masrafha.append(0)
                print("Sabt anjam shod.")
            else:
                print("Tedad mah bayad bishtar az sefr bashad.")

        case "2":
            if len(masrafha) == 0:
                print("Hich masrafi sabt nashode ast.")
            else:
                hazine_kol = 0
                for x in masrafha:
                    nerkh = 1500
                    if x < 100:
                        nerkh = 500
                    else:
                        if x <= 300:
                            nerkh = 1000
                    hazine_kol = hazine_kol + (x * nerkh)
                print("Hazine-ye kol:", hazine_kol, "toman")

        case "3":
            if len(masrafha) == 0:
                print("Hich masrafi sabt nashode ast.")
            else:
                for i in range(len(masrafha)):
                    print("Mah", i + 1, "-> Masraf:", masrafha[i])

                jam = sum(masrafha)
                print("Majmu-e masraf:", jam, "| Tedad mah:", len(masrafha))

                if jam < 100:
                    print("Vaz'iyat: Kam-masraf")
                else:
                    if jam <= 300:
                        print("Vaz'iyat: Motavasset")
                    else:
                        print("Vaz'iyat: Por-masraf")

        case "4":
            print("1. Zire 100: har vahed 500 toman  2. 100 ta 300: har vahed 1000 toman  3. Bishtar az 300: har vahed 1500 toman")
            if input("Khoruj? (bale/kheyr): ").strip() == "bale":
                break

        case _:
            print("Gozine eshtebah ast.")