





mojudi = 5000000

shomare_hesabha = ["1001", "1002"]
nam_hesabha = ["ali", "sara"]
mojudi_hesabha = [1000000, 2000000]

tarakonesha = []

while True:
    print("Mojudi:", mojudi)
    print("Menu shamel-e: 1. Moshahade-ye mojudi, 2. Variz, 3. Bardasht, 4. Enteqal-e vajh, 5. Qavanin va khoruj")
    gozine = input("Gozine: ").strip()

    match gozine:
        case "1":
            print("Mojudi:", mojudi, "| Tedad tarakonesh:", len(tarakonesha))

        case "2":
            m = int(input("Mablagh variz: ").strip())
            if m > 0:
                mojudi = mojudi + m
                tarakonesha.append(m)
                print("Variz shod. Mojudi:", mojudi)
            else:
                print("Adad mo'tabar nist.")

        case "3":
            m = int(input("Mablagh bardasht: ").strip())
            if m > 0 and mojudi >= m:
                mojudi = mojudi - m
                tarakonesha.append(m)
                print("Bardasht shod. Mojudi:", mojudi)
            else:
                print("Namovaffaq (adad ya mojudi).")

        case "4":
            for i in range(len(shomare_hesabha)):
                print(shomare_hesabha[i], nam_hesabha[i], "Mojudi:", mojudi_hesabha[i])

            sh = input("Shomare hesab: ").strip()
            jaygah = None
            for i in range(len(shomare_hesabha)):
                if shomare_hesabha[i] == sh:
                    jaygah = i

            m = int(input("Mablagh enteqal: ").strip())
            if jaygah is not None and m > 0 and mojudi >= m:
                mojudi = mojudi - m
                mojudi_hesabha[jaygah] = mojudi_hesabha[jaygah] + m
                tarakonesha.append(m)
                print("Enteqal shod.")
            else:
                print("Enteqal anjam nashod.")

        case "5":
            print("1. Mojudi avaliye 5000000  2. Variz/Bardasht chandbar  3. Enteqal ba mojudi")
            print("Jam tarakonesha:", sum(tarakonesha))
            if input("Khoruj? (bale/kheyr): ").strip() == "bale":
                break

        case _:
            print("Gozine eshtebah ast.")