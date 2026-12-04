



moojoodi=5000000
while True:
    menue_atm=input("1.moshahede mojoodo 2.variz 3.bardasht pool 4.enteghal vajh 5.exiet:")
    while True:
        match menue_atm:
            case"1":
                print("mojoedi hesab shoma:",moojoodi)
                break
            case"2":
                variz=int(input("mablagh variz ro vared kon:"))
                moojoodi=moojoodi+variz
                print("variz anajm shod")
                print("mojoodi jadid:",moojoodi)
                break
            case"3":
                bardasht=int(input("mablagh bardasht ro vared kon:"))
                moojoodi=moojoodi-bardasht
                if bardasht>moojoodi:
                    print("moojoodi kafi nist")
                else:
                    print("bardasht anjam shod")
                    print("mojoodi jadid:",moojoodi)
                    break 
            case"4":
                enteghal=int(input("mablagh enteghal ro vared kon:"))
                if enteghal<=moojoodi:
                    shomare_hesab=input("shomare hesab ra vared konid:")
                    moojoodi=moojoodi-enteghal
                    print("enteghal anjam shod")
                    print("shomare hesab:",shomare_hesab) 
                    print("moojoodi_jadid",moojoodi)
                if enteghal>moojoodi:
                    print("mojoodi kafi nist")
                    break
            case"5":
                print("exiet")
    break            



















    