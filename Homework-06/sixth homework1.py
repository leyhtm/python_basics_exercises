#تعداد کاراکتر های عددی فایل متنی رو بشمره.
from pythonjsonlogger import exception

try:
    f= open(r"C:\Users\Surface\Desktop\artificial_inteligence.txt","r", encoding="utf-8")
    my_list=f.read().split()
    my_list1=[]
    print(my_list)
    for value in my_list:
        if value.strip().isdigit():
            my_list1.append(int(value))

    print(f"تعداد اعداد متن{len(my_list1)}")
except FileNotFoundError as e:
    print(e)
except exception as a:
    print(a)


