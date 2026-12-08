from datetime import datetime

def even_numbers(start, end):
    for num in range(start, end + 1):
        if num % 2 == 0:
            yield num

print(list(even_numbers(1, 10)))
print(list(even_numbers(5, 15)))
for n in even_numbers(0, 6):
    print(n)


def isInRange(elements, num2, num3):
    for el in elements:
        for num in range(num2, num3 + 1):
            if el == num:
                yield num


def is_even(num):
    return num % 2 == 0

def is_odd(num):
    return num % 2 != 0

def check_number(num, checker):
    return checker(num)

def show_time():
    now = datetime.now()
    print(now.strftime("%d.%m.%Y %H:%M:%S"))

def print_time(func):
    def wrapper():
        print("*" * 25)
        func()
        print("*" * 25)
    return wrapper

show_time = print_time(show_time)
show_time()