# نمرات 3 درس از 3 دانشجو را داشته باشد،
# با وارد کردن اسم هر دانشجو،
#کمترین، بیشترین و میانگین نمرات را نمایش دهد.
students= {
    "leila":[18, 15, 19], "shakila": [20, 17, 18], "anahid": [14,16,15]}
name = input("enter student name: ")
a= students.get(name)
if a:
    print("Grades: ",a)
    print("Minimum: ", min(a))
    print("Maximum: ", max(a))
    print("Average: ",round( sum(a)/len(a),2))
else:
    print("Sorry")
