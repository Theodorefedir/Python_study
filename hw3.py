import time

def odd_numbers(start, end):
    for num in range(start, end + 1):
        if num % 2 != 0:
            yield num

def outside_range(elements, start, end):
    for el in elements:
        if not (start <= el <= end):
            yield el

def draw_horizontal(symbol, length=10):
    print(symbol * length)

def draw_vertical(symbol, height=5):
    for _ in range(height):
        print(symbol)

def show_line(symbol, function_to_call):
    function_to_call(symbol)


def time_it(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Час виконання: {end - start:.4f} секунд")
        return result
    return wrapper

@time_it
def even_numbers(start, end):
    result = []
    for num in range(start, end + 1):
        if num % 2 == 0:
            result.append(num)
    return result


print("Завдання 1:", list(odd_numbers(1, 10)))


nums = [1, 5, 10, 15, 20, 25, 30]
print("Завдання 2:", list(outside_range(nums, 10, 20)))

print("Завдання 3:")
show_line("*", draw_horizontal)
show_line("#", draw_vertical)

print("Завдання 4:")
evens = even_numbers(0, 100000)
print(evens)

print("Завдання 5:")
print(even_numbers(10, 20))



