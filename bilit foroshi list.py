



# List tu dar tu-ye kharidha: [no'-e bilit, tedad, mablagh]
kharidha = []

while True:
    menu=("1.kharid bilit adi 2.kharid bilit vip 3.mohasebe takhfif 4.namayes faktor 5.exit:")

    match menu:
        case "1":
            t = input("Tedad-e bilit-e aadi: ").strip()
            if t.isdigit() and int(t) > 0:
                tedad = int(t)
                mablagh = tedad * 100000
                kharidha.append(["aadi", tedad, mablagh])
                print("Bilit-e aadi sabt shod.")
            else:
                print("Tedad mo'tabar nist.")

        case "2":
            t = input("Tedad-e bilit-e VIP: ").strip()
            if t.isdigit() and int(t) > 0:
                tedad = int(t)
                mablagh = tedad * 200000
                kharidha.append(["VIP", tedad, mablagh])
                print("Bilit-e VIP sabt shod.")
            else:
                print("Tedad mo'tabar nist.")

        case "3":
            if len(kharidha) == 0:
                print("Hich biliti kharidari nashode ast.")
            else:
                tedadha = []
                mablaghha = []
                for kh in kharidha:
                    tedadha.append(kh[1])
                    mablaghha.append(kh[2])

                kol_tedad = sum(tedadha)
                kol_mablagh = sum(mablaghha)

                if kol_tedad > 5:
                    takhfif = int(kol_mablagh * 15 / 100)
                    print("Shamel-e 15 darsad takhfif shodid! Meghdar-e takhfif:", takhfif, "toman")
                else:
                    print("Tedad-e bilit kamtar ya mosavi-ye 5 ast (bi takhfif).")

        case "4":
            if len(kharidha) == 0:
                print("Faktor khali ast.")
            else:
                tedadha = []
                mablaghha = []
                for kh in kharidha:
                    print("No':", kh[0], "| Tedad:", kh[1], "| Mablagh:", kh[2])
                    tedadha.append(kh[1])
                    mablaghha.append(kh[2])

                kol_tedad = sum(tedadha)
                kol_mablagh = sum(mablaghha)
                takhfif = 0

                if kol_tedad > 5:
                    takhfif = int(kol_mablagh * 15 / 100)

                mablagh_nahayi = kol_mablagh - takhfif
                print("Kol-e tedad:", kol_tedad, "| Mablagh-e kol:", kol_mablagh)
                print("Takhfif:", takhfif, "| Mablagh-e nahayi:", mablagh_nahayi, "toman")

        case "5":
            print("Kharej shodid.")
            break

        case _:
            print("Gozine eshtebah ast.")