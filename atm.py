


mojodi=5000000

while True:
    print("1.mojodi")
    print("2.variz")
    print("3.bardasht")
    print("4.enteghal")
    print("5.  ")
    print("6.khoroj")

    entekhab= int(input("gozine ro vared kon:"))
    if entekhab==1:
        print("mojodi hesabe shoma:",mojodi)

    if entekhab==2:
        variz=int(input("mablagh varizi ro vared kon:"))
        mojodi=mojodi+variz
        print("variz anjam shod")
        print("mojodo jadid:",mojodi)
    if entekhab==3:
        bardasht=(int(input("mablagh bardashti ro vared kon:")))
        mojodi= mojodi-bardasht
        print("bardasht anjam shod")
        print("mojodi jadid:",mojodi)
        if bardasht>mojodi:
            print("bardasht anjam nashod kambod vajh")
    if entekhab==4:
        enteghal=int(input("mablagh enteghal ro vared kon:"))
        if enteghal<=mojodi:
            shomare_hesab=input("shomare hesab ra vared konid:")
            mojodi=mojodi-enteghal
            print("enteghal anjam shod")
            print("shomare hesab:",shomare_hesab)
            print("mojodi_jadod",mojodi)
        if enteghal>mojodi:
            print("mojodi kafi nist")
    if entekhab==5:
        print("khali")
    if entekhab==6:
        print("khoroj az barnameh")
        break
    if entekhab<1 or entekhab>6:
        print("error")
