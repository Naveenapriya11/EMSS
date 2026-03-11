def calcualtor():
    print("1. Add")
    print("1. Subtract")
    print("1. multiply")
    print("1. Divide")
    choice = input ("Choose operation(1/2/3/4): ")
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    if choice =="1":
        print("Result:" , a+b)
    elif choice =="2":
        print("Result:", a-b)
    elif choice =="3":
        print("Result:", a*b)
    elif choice =="4":
        if b !=0:
         print("Result:", a/b)
        else:
            print("Cannot divide by zero")
    else:
         print("Invalid choice")    
calcualtor()        