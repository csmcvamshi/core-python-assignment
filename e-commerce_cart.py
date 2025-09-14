cart = eval(input())

def calc(cart):
    sum=0
    for i in cart.keys():
        sum+=cart[i]
    return sum

print("Total price ", calc(cart))