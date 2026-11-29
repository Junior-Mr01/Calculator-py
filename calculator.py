num = int(input("How many numbers you have(max5)?"))
if(num<=5):
    cal =int(input("what do you want to calculate? 1for sum,2for dif ,3 for mul,4for div"))
    if (num==5):
        a=int(input("1."))
        b=int(input("2."))
        c=int(input("3."))
        d=int(input("4."))
        e=int(input("5."))
        if(cal==1):
            print(a+b+c+d+e)
        elif(cal==2):
            print(a-b-c-d-e)
        elif(cal==3):
            print(a*b*c*d*e)
        elif(cal==4):
            print(a//b//c//d//e)
    elif(num==4):
        a=int(input("1."))
        b=int(input("2."))
        c=int(input("3."))
        d=int(input("4."))
        if(cal==1):
            print(a+b+c+d)
        elif(cal==2):
            print(a-b-c-d)
        elif(cal==3):
            print(a*b*c*d)
        elif(cal==4):
            print(a//b//c//d)
        
    elif(num==3):
        a=int(input("1."))
        b=int(input("2."))
        c=int(input("3."))
        if(cal==1):
            print(a+b+c+d+e)
        elif(cal==2):
            print(a-b-c)
        elif(cal==3):
            print(a*b*c)
        elif(cal==4):
            print(a//b//c)    
    elif(num==2):
        a=int(input("1."))
        b=int(input("2."))
        if(cal==1):
            print(a+b)
        elif(cal==2):
            print(a-b)
        elif(cal==3):
            print(a*b)
        elif(cal==4):
            print(a//b)

else:print("num is not calculatable")