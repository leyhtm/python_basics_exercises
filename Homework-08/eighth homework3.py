#تابع محاسبه مالیات
def net_income(total_income:int,deduction:int)->int:
    """
    calculate the net income
    :param total_income: total income
    :param deduction: deduction
    :return: net income
    """
    return  total_income-deduction
def calculate_tax(total_income:int,deduction:int)->float:
    net= net_income(total_income,deduction)
    tax= net*0.2
    return tax
total=int(input("enter total income:"))
deduction=int(input("enter deduction:"))
print("Tax:",calculate_tax(total,deduction))
