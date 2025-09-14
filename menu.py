menu = eval(input("initial_menu= "))

def add(l, item):
    l.append(item)
    return l

def remove(l, item):
    try:
        l.remove(item)
        return l
    except ValueError:
        print("No such item in menu.")
        return l

def check(l, item):
    if item in l:
        print("Availability= ",item, " is available")
    else:
        print("Availability= ",item, "is not available")
add_item = input("add_item= ")
remove_item = input("remove_item= ")
ch = input("check_item= ")

menu = add(menu, add_item)
menu = remove(menu, remove_item)
print("Updated_menu= ",menu)
check(menu, ch)

print("Final menu:", menu)
