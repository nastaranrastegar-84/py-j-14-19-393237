


tedad_bilit_adi=0
tedad_bilit_vip=0
mablagh_kol=0
takhfif=0
while True:
    menu_cinema=input("1.kharid adi 2.kharid vip 3.takhfif 4.faktor 5.exit:")

    match menu_cinema:
        case"1":
            tedad=int(input("tedad bilit adi ra vared konid: "))
            tedad_bilit_adi+=tedad
            mablagh_kol+tedad=tedad*100
            print("bilit adi ezafe shod")
        case"2":
            tedad=int(input("tedad bilit vip ra vared konid: "))
            tedad_bilit_vip+=tedad
            mablagh_kol+tedad=tedad*200
            print("bilit vip ezafe shod")
        case"3":
            kol_bilit=tedad_bilit_adi+tedad_bilit_vip
            if kol_bilit>5:
                takhfif=mablagh_kol*0.15
                print("15 darsad takhfif emal shod:",takhfif)
            if kol_bilit<=5:
                takhfif=0
                print("takhfif shamel hal shoma nemishavad(bayad bishtar az 5 bilit kharid konid)") 
        case"4":
            kol_bilit=tedad_bilit_adi+tedad_bilit_vip
            mablagh_nahaee=mablagh_kol-takhfif
            print("faktor")
            print("tedad bilit adi:",tedad_bilit_adi)
            print("tedad bilit vip:",tedad_bilit_vip)
            print("kol bilit:",kol_bilit)
            print("mablagh kol:", mablagh_kol)
            print("takhfif:",takhfif)
            print("mablagh nahaee:", mablagh_nahaee)
        case"5":
            print("exit")
            break    
        case _:
            print("gozine vojod nadareeee!")















                            
            

