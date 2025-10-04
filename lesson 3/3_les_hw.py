user_info = {"name": "admin",
             "password": "password123"
}

if user_info.get("password") == input("Enter your password: "):
    print("Welcome")
else:
    print("Wrong password")


print("----")

days_of_week = {
    1: "monday",
    2: "tuesday",
    3: "wednesday",
    4: "thursday",
    5: "friday",
    6: "saturday",
    7: "sunday"
    }

day_input = int(input("take the day: "))
if day_input < 1 or day_input > 7:
    print("Invalid")
elif day_input in days_of_week:
        print("today is", days_of_week[day_input])
else:
        print("error")

print("----")

some_number = int(input("введіть число: "))
number = 1
total_sum = []
while number <= 10:
    print(f"{number} * {some_number} = {number*some_number}")
    total_sum.append(number*some_number)
    number += 1

print(sum(total_sum))


print("----")

factorial = int(input("enter the number: "))
n = 1
while factorial > 1:
    n *= factorial
    factorial -= 1
    print(n)


print("----")

n = 1
while n < 50:
    if  n % 2 == 0:
        print(n)
    n += 1


print("----")

n = 2
while n < 50:
    m = 0
    for i in range(2, n):
        if n % i == 0 and n != 1 and n != i:
            m += 1
            break
    if m == 0:
        print(n)
    n += 1


