import logging

from pyparsing import Forward

logging.basicConfig(filename='seventh homework.log',
                    level=20,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
#تابع خواندن منو از فایل
def read_menu()->dict:
    """
    Function to read the menu file
    :return: dictionary with menu info
    """
    menu={}
    try:
        with open('../menu.txt') as menu_file:
            content = menu_file.readlines()
            for line in content:
                name, price=line.strip().split(',')
                menu[name]=int(price)
        logging.info(msg="menu loaded successfully")
        return menu
    except FileNotFoundError as error:
        logging.error(msg="menu file not found, please try again")
        print (error, "menu file not found")
    except ValueError as error:
        logging.error(msg="invalid menu format")
        print (error, "error in menu file")
    return menu
result=read_menu()

#تابع نمایش منو
def show_menu(menu:dict)-> None:
    """
    show the menu on the screen

    """
    print ("\n-------------MENU--------------")
    for name, price in menu.items():
        print(name,":",price,"Toman")
#تابع ثبت سفارش
def tke_order(menu:dict)-> list:
    orders=[]
    while True:
        show_menu(menu)
        choice = input("\nEnter a food name or (done): ").strip().lower()
        if choice.lower()=="done":
            logging.info(msg="costumer done his order ")
            break
        if choice not in menu:
            print("this item is not in the menu")
            logging.warning(msg="invalid item: "+choice)
            continue
        orders.append (choice)
        logging.info(msg="order: "+choice)
        print("added to order")
    return orders
#تابع چاپ فاکتور
def print_bill(menu:dict, orders:dict)->None:
    """
    prints the bill

    """
    total=0
    print("\n------------------BILL-------------------")
    for name in orders:
        price=menu[name]
        total+=price
        print(name,":",price,"Toman")
    print("-------------------------")
    print("total:",total, "toman")
    logging.info(f"totalbill: {total}")
def main():
    menu = read_menu()
    if not menu:
        print("menu is empty or not available")
        return
    orders=tke_order(menu)
    print_bill(menu, orders)
main()

