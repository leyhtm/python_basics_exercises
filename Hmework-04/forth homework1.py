#برنامه شبیه ساز atm بنویس که کاربر بتونه موجودی حسابشو ببینه
#بتونه واریز و برداشت بکنه و گزینه خروج داشته باشه.
account= {'balance' : 0}
while True:
    print (" 1. Balance \n 2. Deposit \n 3. Withdraw \n 4. Exit")
    choice = input ("Enter your choice: ")
    if choice == "1":
        print ("Your balance is: ", account['balance'])
    elif choice == "2":
        deposit = int(input("Enter your deposit amount: "))
        account['balance'] += deposit
        print ("Your balance is: ", account['balance'])
    elif choice == "3":
        withdraw = int(input("Enter your withdraw amount: "))
        if withdraw <= account['balance']:
            account['balance'] -= withdraw
            print ("Your balance is: ", account['balance'])
        else:
            print("you do not have enough money")
    elif choice == "4":
        break
    else:
        print("Please enter a valid choice")


    print()
    #پرینت خالی برای فاصله انداختن بین هر عملیات در خروجی.
