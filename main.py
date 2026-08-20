def new_num(x, y):
    product = x * y
    sum = int(x) + int(y)
    if product >= 1000:
        return sum
    else:
        return (product)
    
print(new_num(20, 16))
print(new_num(20, 524))
print(new_num(7, 16))
print(new_num(380, 16))
