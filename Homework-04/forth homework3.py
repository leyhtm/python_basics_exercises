#برنامه مدیریت مخاطبین با ویزگی
#جستوجوی مخاطب
#افزودن مخاطب
#تغییر شماره مخاطب
contacts= {"ilia": '09123476548',
           "matin": '09025108006',
           "hoodin": '09120639405'}
while True:
    print ("\n 1. search a contact \n 2. add a contact \n 3. delete a contact \n 4. exit")
    choice = input ("Enter your choice: ")
    #search a contact
    if choice == "1":
        name = input("Please enter a name: ")
        a= contacts. get(name)
        if a:
            print(a)
        else:
            print("contact not found")
    #add a contact
    elif choice == "2":
        new_name= input("Please enter a new contact name: ")
        new_phone= input("Please enter a new contact phone number: ")
        contacts[new_name]= new_phone
        print(contacts)
    #delete a contact
    elif choice == "3":
        name= input("Enter contact name to delete:")
        if name in contacts:
            del contacts[name]
            print("contact deleted successfully")
        else:
            print("contact not found")
        print(contacts)
    elif choice == "4":
        break
    else:
        print("Please enter a valid choice")
