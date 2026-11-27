print("=" *40)
print("==============ELECTRICITY BILL CALCULATOR==========")
print("=" *40)
#user input
name = input(" Enter you name:")
units = float(input("Enter the untis you consumed:"))
#calculate electricity bill
if units>1000:
    bill = units*10
elif units>700:
    bill = units*7
elif units>500:
    bill  = units*5
elif units>200:
    bill  = units*3
elif units>100:
    bill  = units*2
elif units>0:
    bill = units*0
    print("you dont need to pay the bill")
fixed_charge = 50
total_bill = bill + fixed_charge
#dispaly user info 
print("\n==========Electricity BILL============")
print("coustomer name:",name)
print(f"units consumed{units}")
print("Electricity charge: Rs.",round(bill,2))
print("Fixed change:Rs.",fixed_charge)
print("="*40)
print("Total Electricity Bill Rs",round(total_bill,2))
print("="*40)

    





