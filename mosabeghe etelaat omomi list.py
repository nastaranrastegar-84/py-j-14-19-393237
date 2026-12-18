



emtiazha = []

soalat = [
    ["joghrafia", "1. Paytakhte Iran kodam ast? 1) Tehran 2) Qom 3) Tabriz 4) Yazd", "1"],
    ["joghrafia", "2. Bozorgtarin qarre kodam ast? 1) Orupa 2) Afriqa 3) Asia 4) Amerika", "3"],
    ["joghrafia", "3. Tulanitarin rud-e Iran kodam ast? 1) Zayandehrud 2) Karun 3) Aras 4) Sefidrud", "2"],
    ["joghrafia", "4. Dar che keshvari borj-e Eiffel ast? 1) Italia 2) Espania 3) Faransah 4) Alman", "3"],
    ["joghrafia", "5. Kouchiktarin keshvar-e jahan kodam ast? 1) Monako 2) Vatikan 3) Qatar 4) Malta", "2"],
    ["tarikh", "6. Kurosh-e Kabir banie kodam doudman bud? 1) Sasanian 2) Ashkanian 3) Hakhamaneshian 4) Safavieh", "3"],
    ["tarikh", "7. Jang-e jahani-ye dovvom che sali tamam shod? 1) 1945 2) 1939 3) 1918 4) 1950", "1"],
    ["tarikh", "8. Avalin ensan dar che sali be mah raft? 1) 1965 2) 1969 3) 1972 4) 1961", "2"],
    ["tarikh", "9. Paytakhte Hakhamaneshian dar marasem-e bahari kodam bud? 1) Takht-e Jamshid 2) Susa 3) Hamadan 4) Rey", "1"],
    ["tarikh", "10. Divar-e Berlin che sali foru rikht? 1) 1989 2) 1991 3) 1979 4) 1980", "1"]
]

while True:
    menu=("1.shoro mosabeghe(1.joghrafi 2.tarikh)  2.moshade emtiaz 3.namyesh rotbe 4.exit:")

    match menu:
        case "1":
            bakhsh = input("Bakhsh ra entekhab konid (1: joghrafia, 2: tarikh): ").strip()
            nam_bakhsh = None
            if bakhsh == "1":
                nam_bakhsh = "joghrafia"
            else:
                if bakhsh == "2":
                    nam_bakhsh = "tarikh"

            if nam_bakhsh is None:
                print("Bakhsh na-mo'tabar ast.")
            else:
                emtiaz_bazi = 0
                soalhaye_bakhsh = []
                for s in soalat:
                    if s[0] == nam_bakhsh:
                        soalhaye_bakhsh.append(s)

                for s in soalhaye_bakhsh:
                    print(s[1])
                    pasokh = input("Pasokh (1 ta 4): ").strip()
                    if pasokh.isdigit() and pasokh == s[2]:
                        emtiaz_bazi = emtiaz_bazi + 10
                        print("Dorost! +10 emtiaz")
                    else:
                        print("Nadorost. Pasokh:", s[2])

                emtiazha.append(emtiaz_bazi)
                print("Emtiaz-e in bazi:", emtiaz_bazi)

        case "2":
            print("Tedade bazi-ha:", len(emtiazha), "| Majmu-e emtiaz:", sum(emtiazha))

        case "3":
            jam = sum(emtiazha)
            if jam >= 80:
                print("Rotbeh: Aali (Emtiaz:", jam, ")")
            else:
                if jam >= 40:
                    print("Rotbeh: Motavasset (Emtiaz:", jam, ")")
                else:
                    print("Rotbeh: Za'if (Emtiaz:", jam, ")")

        case "4":
            print("Emtiaz-e nahayi:", sum(emtiazha))
            if input("Khoruj? (bale/kheyr): ").strip() == "bale":
                break

        case _:
            print("Gozine eshtebah ast.")