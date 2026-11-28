#برنامه ای بنویسید
# نمرات دانش اموز را دریافت کند و معدل را محاسبه کند.
my_list=[]
while True:
    score= float(input("Enter your score (-1 to finish): "))
    if score == -1:
        break
    my_list.append(score)

print(my_list)

average_of_the_list= sum(my_list)/len(my_list)
print(f"The average score is {average_of_the_list}")
