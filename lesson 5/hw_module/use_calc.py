import calculator1
a = int(input("Enter first number: "))
b = int(input("Enter second: "))

print(f"a is {a}")
print(f"b is {b}")

add1 = calculator1.add(a, b)
print(f"add a+b = {add1}")

subtract1 = calculator1.subtract(a,b)
print(f"subtract a-b = {subtract1}")

multi1 = calculator1.multiply(a,b)
print(f"multiply a*b : {multi1}")

divide1 = calculator1.divide(a,b)
print(f"divide a/b : {divide1}")

