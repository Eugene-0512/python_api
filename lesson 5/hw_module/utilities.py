
#numbers = [1, 2, 3, 4, 5]

def calculate_average(numbers):
    sum = 0
    for number in numbers:
        sum += number
    return sum/len(numbers)

#print(calculate_average(numbers))

def find_max(numbers):
    max_number = max(numbers)
    return max_number

#print(find_max(numbers))