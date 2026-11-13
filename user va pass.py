


while True: 
    username= input("enter username:")
    password=int (input("enter password:"))
    age=int(input("enter your age :"))
    if username=="nastaran" and password==1234:
        print("log in")
        if age>=18:
            print("your welcome")
        else:
            print("you are under")
    else:
        break
    
