


tabaghhe_feli=0
harekat_ha=[]

while True:
    menu=("1.entekhab tabaghe 2.namayesh tabaghe feli 3.bazgasht be tabaghe sefr 4.exit:")
    print=input("tabaghe feli:",tabaghhe_feli)

    match menu:
        case"1":
            maghsad=int(input("tabaghee maghsad(0 ta 10):"))
            if maghsad<0 or maghsad>10:
                print("add vared shode dar menu nist!:")
            else:
                if maghsad>tabaghhe_feli:
                    for t in range(tabaghhe_feli+1, maghsad+1):
                        print("tabaghe:",t)  
                        harekat_ha.append(1)  
                else:
                    for t in range(tabaghhe_feli-1, maghsad-1):
                        print("tabaghe:",t)  
                        harekat_ha.append(1)
                tabaghhe_feli= maghsad
                print("resid be tabaghe:", tabaghhe_feli)         
        case"2":
            print("namayesh tabaghe feli:",tabaghhe_feli)
            print("kole harekat ha:",sum(harekat_ha),"tedad marhale:",len(harekat_ha))
        case"3":
            if tabaghhe_feli>0:
                for t in range (tabaghhe_feli -1,-1,-1): 
                    print("tabaghe:",t) 
                    harekat_ha.append(1)  
                tabaghhe_feli=0
            print("alan dar tabaghe 0 hastid.kole harekat ha:"sum(harekat_ha))
        case"4":
            print("exit:") 
            break                   
        case _:
            print("gozine kharej az mahdode")