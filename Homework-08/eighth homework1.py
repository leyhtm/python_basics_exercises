#تابعی که اعداد دریافت کند و مجموع ارقام آن را تحویل دهد
while True:

    def digit_counter(x:int)->int:
        """
        this function counts the number of digits in an integer
        :param x: a number
        :return: sum of digits
        """
        a=str(x)
        total=0
        for c in a:
            total=total+int(c)
        return total


    digit = int(input("Enter a number: "))
    print(digit_counter(digit))


