





soalat = [
    ["1. Dar cheragh-e rahnemai, rangi ke be ma'naye istadan ast kodam ast? 1) Sabz 2) Zard 3) Qermez 4) Abi", "3"],
    ["2. Dar sabqat-e chap-gardish, be kodam samat bayad rahnema bezanim? 1) Rast 2) Chap 3) Hichkodam 4) Har du", "2"],
    ["3. Hade-aksar sor'at dar shahr-haye aadi (dar surat-e nabud-e tablo) chand ast? 1) 50 2) 60 3) 80 4) 100", "1"],
    ["4. Olaviyat-e obur dar meydan ba kist? 1) Vasile-ye vared-shavande 2) Vasile-ye darun-e meydan 3) Motur-savar 4) Hichkas", "2"],
    ["5. Estefade az kamarbend-e imani baraye che kasi elzami ast? 1) Faghat ranandeh 2) Faghat sarneshin-e jolo 3) Hame-ye sarneshinan 4) Faghat dar bozorgrah", "3"],
    ["6. Khat-e keshide-shode-ye mostamar (saaf va bi-qot'i) dar vasat-e jaddah che ma'nai darad? 1) Sabqat mojaz ast 2) Sabqat mamnu' ast 3) Tavafof mojaz ast 4) Dor zadan mojaz ast", "2"],
    ["7. Dar mabadi-ye vorudi-ye shahr-ha sor'at bayad cheguneh bashad? 1) Ziad 2) Kam va ba ehtiyat 3) Sabet 100 4) Bi-tavajjohi", "2"],
    ["8. Tablo-ye mosallas-e qermez-rang che ma'nai darad? 1) Dasturi 2) Ekhtari / Khati 3) Ettela'ati 4) Park mamnu'", "2"],
    ["9. Dar hava-ye barani ya مه-alud fasele-ye tuli ba mashin-e jolo bayad cheguneh bashad? 1) Kamtar 2) Bishtar 3) Sefr 4) Farqi nadarad", "2"],
    ["10. Estefade az telefon-e hamrah hangam-e ranandegi cheguneh ast? 1) Faghat dar sor'at-e kam 2) Mamnu' ast 3) Faghat dar kuche 4) Azad ast", "2"]
]

emtiazha = []
azmun_dade_shode = False

while True:
    print("Mojudi-ye emtiaz:", sum(emtiazha))
    menu=("1.shoro azmon 2.namyesh natije 3.exit:")

    match menu:
        case "1":
            emtiaz_feli = []
            for s in soalat:
                print(s[0])
                pasokh = input("Pasokh (1 ta 4): ").strip()
                if pasokh.isdigit() and pasokh == s[1]:
                    emtiaz_feli.append(2)
                    print("Dorost! +2 emtiaz")
                else:
                    emtiaz_feli.append(0)
                    print("Nadorost. Pasokh-e dorost:", s[1])

            emtiazha = emtiaz_feli
            azmun_dade_shode = True
            print("Azmun tamam shod. Nomre-ye shoma:", sum(emtiazha), "az", len(soalat) * 2)

        case "2":
            if azmun_dade_shode is False:
                print("Hanuz azmuni dade nashode ast.")
            else:
                nomre = sum(emtiazha)
                print("Nomre-ye shoma:", nomre)
                if nomre >= 14:
                    print("Vaz'iyat: Qabul")
                else:
                    print("Vaz'iyat: Mardud")

        case "3":
            print("Khoruj.")
            break

        case _:
            print("Gozine eshtebah ast.")