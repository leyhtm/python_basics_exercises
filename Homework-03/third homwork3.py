#write a program that find the digits inside a string.
my_list=[]
digits=[]
while True:
    name= (input("Enter a name with digit (-1 to finish): "))
    if name == '-1':
        break
    my_list.append(name)
print(my_list)

for x in my_list:
    for i in x:
        if i.isdigit():
            digits.append(i)
print(digits)
