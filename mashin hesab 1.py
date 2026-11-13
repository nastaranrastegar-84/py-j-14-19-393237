


num1= float(input("add 1 ro vared kon:"))
num2= float(input("add 2 ro vared kon:"))
add =input("entekhab amaliat")
if add =="1":
    print(num1+num2)
if add =="2":
    print(num1-num2)
if add=="3":
    print(num1*num2)    
if add =="4":
    if num2 == 0:
        print("taghsim bar 0 nemishe")
    else:
        print(num1/num2)  
if add=="5":
    print(num1**num2) 
if add=="1" or add=="2" or add=="3" or add=="4"or add=="5":
    print("mohasebe anjam shod")
else:
    print("eshtebah")