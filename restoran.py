

while True:
    Menu_restoran=input("1.irani:")
    while True:
        match Menu_restoran:
            case"1":
                Menu_restoran=input("1.ghorme 400 2.ghime 400 3.kabab 600 4.exit:")
                match Menu_restoran:
                    case"1":
                        tedad_ghorme=int(input("tedad ghorme:"))
                        print(tedad_ghorme*400*1.1)
                        break
                    case"2":
                        tedad_ghime=int(input("tedad ghime:")) 
                        print(tedad_ghime*400*1.1)   
                        break
                    case"3":
                        tedad_kabab=int(input("tedad_kabab:"))    
                        print(tedad_kabab*600*1.1)
                        break
                    case"4":
                        print(exit)  
    break                    
                