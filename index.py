t1 = tuple(map(int, input("Enter first tuple: ").split()))
t2 = tuple(map(int, input("Enter second tuple: ").split()))
product = [x * y for x, y in zip(t1, t2)]
print("Tuple Product:", tuple(product))
