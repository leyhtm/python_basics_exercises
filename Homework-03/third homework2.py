#create a list content 5 names of your choice.
# display the names whose first character is "s".
my_list=[]
my_list2=[]
for _ in range (5):
    names = (input("enter a name: "))
    my_list.append(names)
print(my_list)
for i in range (5):
    name= my_list[i]
    if name [0] == "s":
        my_list2.append(name)
print(f"\n the names whose first character is 's' are: {my_list2}")


