appointments={"1":{"title":"doctor","date":"9aban","time":"17pm"}}
while True:
    print("enter your choice:\n 1.show all appointments\n 2.search an appointment based on its title\n "
          "3.add an appointment\n 4.delete an appointment\n 5.exit")
    choice=int(input("enter your choice:"))
    if choice==1:
        print("appointments:")
        for k,v in appointments.items():
            print("----------------------------")
            print("number: ", k)
            print("title: ", v["title"])
            print("date and time: ", v["date"],v["time"])
            print("----------------------------")
            print()
    elif choice==2:
        search_appointment=input("enter an appointment:")
        for k,v in appointments.items():
            if search_appointment==v["title"]:
                print(f"the {k} appointment with title {v['title']} and date {v['date']} and time {v['time']}")
                break
            else:
                print(f"the {search_appointment} does not exist")
    elif choice==3:
        number=input("enter new appointment's number:")
        if number in appointments.keys():
            print(f"the {number} appointment with number {number} already exists")
        else:
            new_title=input("enter new appointment's title:")
            new_date=input("enter new appointment's date:")
            new_time=input("enter new appointment's time:")
            appointments.update({number:{"title":new_title,"date":new_date,"time":new_time}})
            print("new appointment has been added successfully")
    elif choice==4:
        title = input("enter new appointment's title:")
        for k in appointments:
            if appointments[k]["title"] == title:
                appointments.pop(k)
                print("appointment deleted successfully")
                break
            else:
                print("the appointment does not exist")

    elif choice==5:
        break
    else:
        print("please enter a valid choice")
print()

