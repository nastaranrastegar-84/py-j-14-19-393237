

emtiaz=0

while True:
    print("mosabeghe etalat omoomi")
    print("wellcome")

    while True:
        menu_mosabeghe=input("1.soalat 2.emtiaz 3.exit:")
        match menu_mosabeghe:
            case"1":
                soal1=input("1.bozorg tarin oghyanos jahan chist? 1.atlas 2.aram 3.hend:")
                match soal1:
                    case"1":
                        print("eshtebah")
                        emtiaz=0
                    case"2":
                        print("dorost")
                        emtiaz=emtiaz+10
                    case"3":
                        print("eshtebah")
                        emtiaz=0         
                soal2=input("2.bozorgtarin hivan donya? 1.fil 2.nahang abi 3.zarafe:")
                match soal2:
                    case"1":
                        print("eshtebah")
                        emtiaz=0
                    case"2":
                        print("dorost")
                        emtiaz=emtiaz+10
                    case"3":
                        print("eshtebah")
                        emtiaz=0
                soal3=input("3.khorshid az kodam samt tolo mikonad?1.gharb 2.shargh 3.shomal:")
                match soal3:
                    case"1":
                        print("eshtebah")
                        emtiaz=0
                    case"2":
                        print("dorost")
                        emtiaz=emtiaz+10
                    case"3":
                        print("eshtebah")
                        emtiaz=0         
                soal4=input("4.paytaght farnce kojast? 1.berlin 2.rom 3.paris:")
                match soal4:
                    case"1":
                        print("eshtebah")
                        emtiaz=0
                    case"2":
                        print("eshtebah")
                        emtiaz=0
                    case"3":
                        print("dorost")
                        emtiaz=emtiaz+10
                soal5=input("5.range khon chiee? 1.gharmez 2.abi 3.sabz:")
                match soal5:
                    case"1":
                        print("dorost")
                        emtiaz=emtiaz+10
                    case"2":
                        print("eshtebah")
                        emtiaz=0
                    case"3":
                        print("eshtebah")
                        emtiaz=0
                soal6=input("6.zaban rasmi brezil chist? 1.espanish 2.english 3.portugal:")
                match soal6:
                    case"1":
                        print("eshtebah")
                        emtiaz=0
                    case"2":
                        print("eshtebah")
                        emtiaz=0
                    case"3":
                        print("dorost")
                        emtiaz=emtiaz+10
                soal7=input("7.kodam sayare be zamin nazdik tar ast? 1.zohre 2.zohal 3.nepton:")
                match soal7:
                    case"1":
                        print("dorost")
                        emtiaz=emtiaz+10
                    case"2":
                        print("eshtebah")
                        emtiaz=0
                    case"3":
                        print("eshtebah")
                        emtiaz=0
                soal8=input("8.chand rang dar rangin kaman hast? 1.6 2.8 3.7:")
                match soal5:
                    case"1":
                        print("eshtebah")
                        emtiaz=0
                    case"2":
                        print("eshtebah")
                        emtiaz=0
                    case"3":
                        print("dorost")
                        emtiaz=emtiaz+10
                soal9=input("9.kodam heyvan parvaz mikonad? 1.kaftar 2.gorbe 3.asb:")
                match soal5:
                    case"1":
                        print("dorost")
                        emtiaz=emtiaz+10
                    case"2":
                        print("eshtebah")
                        emtiaz=0
                    case"3":
                        print("eshtebah")
                        emtiaz=0
                soal10=input("10.vahed pool japan? 1.dolar 2.yen 3.lir:")
                match soal10:
                    case"1":
                        print("eshtebah")
                        emtiaz=0
                    case"2":
                        print("dorost")
                        emtiaz=emtiaz+10
                    case"3":
                        print("eshtebah")
                        emtiaz=0
            case"2":
                print("emtiaz shoma:", emtiaz)
            case"3":
                print("khproj") 
                break   

                
                
                
                
                
                















