print("========Python Bank==========")
balance = 100000
correct_pin = 1234
print("---------wellcome to the bank---------")
pin = int(input("Enter the pin."))
if pin == correct_pin:
    print("\nLogin successfull!")
    while True:
        print("\n_________ATM Menu_________")
        print("1.Check Balance")
        print("2.deposite money")
        print("3.withdraw money")
        print("4.EXIT!!")
        choice = int(input("Enter the choice:"))
        if choice == 1:
            print("your account balance is :",balance)
        elif choice == 2:
            amount = int(input("Enter amount to deposite:"))
            if amount>0:
                balance = amount+balance
                print("successfully deposite Rs:",amount)
                print("update Balance: RS",balance)
            else:
                print("invalid deposite amount!")
        elif choice == 3:
            amount = int(input("enter amount to withdraw:"))
            if amount<=0:
                print("invalid withdrawl amount!")
            elif amount<=balance:
                balance = balance - amount
                print("please collect your cash!")
                print("your remaining balance is :",balance)
            else:
                print("Insufficient balance!")
        elif choice == 4:
            print("thanku for using ATM!")
            break
        else:
            print("INVALID CHOICE!! please try again.")
else:
    print("incorrect PIN!! access Denied.")      
    print("_________Thank YOU__________ ")   
    print("_"*40)  
            

