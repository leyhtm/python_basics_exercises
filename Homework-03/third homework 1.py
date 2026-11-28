#write a program that gets the user's age
# and determine their age group according to the table

while True:
    age = int(input("Enter your age: "))
    if 0 <= age < 6:
        print("Your are infant")
    elif 6 <= age < 18:
        print("your are teenager")
    elif 18 <= age < 45:
        print("you are young")
    elif 45 <= age < 60:
        print("you are middle-aged")
    elif age >= 60:
        print("you are old")
    else:
        print("wrong age")