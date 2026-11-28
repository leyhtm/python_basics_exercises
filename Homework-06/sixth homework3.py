#how many names are there in the list
#is the name "rose" in the list?
#store all names that start with the letter m or M in the list
#write all names that end with the letter "a" into a separate file named a_names.txt
try:
    F= open(r"C:\Users\Surface\Downloads\names.txt","r")
    my_list = F.read().split()
    print(my_list)
    print(f"{len(my_list)} names are there in the list")
    print()
    for name in my_list:
        if name.lower() == "rose":
            print("rose is in the list")
            break
        else:
            print("rose is not in the list")
            print()
            break
    m_names=[]
    for name in my_list:
        if name.startswith(("m","M")):
            m_names.append(name)
    print(m_names)
    print(f"{len(m_names)} names are there in the list that start with m")
    print()
    ends_with_a_list=[]
    for name in my_list:
        if name.endswith("a"):
            ends_with_a_list.append(name)
    print(ends_with_a_list)
    print(f"{len(ends_with_a_list)} names are there in the list that end with a")
    print()
except FileNotFoundError as e:
    print("file not found",e)
except Exception as e:
    print(e)


