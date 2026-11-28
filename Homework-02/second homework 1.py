#لیستی از اعداد ایجاد کنید.
# اعداد مثبت داخل لیست را در خروجی چاپ کنید.
my_list = []
my_list2=[]
for i in range(5):
       numbers= int(input("Enter a number: "))
       my_list.append(numbers)
       if numbers > 0:
           my_list2.append(numbers)
print(my_list)
print(my_list2)
