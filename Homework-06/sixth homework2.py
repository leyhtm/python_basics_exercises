#برنامه ای بنویسید که بزرگترین عدد داخل یک لیست را پیدا کند
my_list=[1,2,3,4,5,6,7,8,9,-7,-2,56,78,45,34,98,23]
biggest= my_list[0]
for value in my_list:
    if value>biggest:
        biggest=value
print("the biggest number in the list is:",biggest)