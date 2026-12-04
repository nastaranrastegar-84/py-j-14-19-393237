



from os import system 
data=[]
list_info=[]
while True:
    print("welcome")
    while True:
        name=input("esmo bego:")
        if name=="" or name.isspace()==True or name.isdecimal()==True:
            system("cls")
            print("eshtebaheee")
            continue
        else:
            print("name ok")
            list_info.append(name)
            print(list_info)
        while True:
            phone=input("phone")
            if phone=="" or phone.isspace()==True :
                system("cls")
                ("eshteb")

                if phone.isdigit()!=True and len(phone)!=11 or phone.startswith("09")!=True:
                    print("vay")
            else:
                print("ok")
                list_info.append(phone)
                print(list_info)
                break
        while True:
            kode_posti=input("kode posti") 
            if kode_posti=="" or kode_posti.isspace()==True:
            
                system("cls")
                print("eshteb")
                continue
            if len(kode_posti)!=10 and phone.isalpha()==True:

                print("OK")
                list_info.append(kode_posti)  
                print(list_info) 
            else:
                print("nor ok")
                user=input("user :")
                password=input("pass:")
                list_info.append(user)
                list_info.append(password)
                print(list_info)
                data.append(list_info)
                print(data)
                print("tamome")
                break

                            




    