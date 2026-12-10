def fibonaci(start, end):
    f = 0
    b = 1
    while f <= end:
        if f>=start:
            yield f
        c = f + b
        f = b
        b = c

def addLists(list1 = [], list2 = []):
    length = max(len(list1), len(list2))
    for i in range(length):
        a = list1[i] if i < len(list1) else 0
        b = list2[i] if i < len(list2) else 0
        yield a + b

def cubedPower(number):
    return number ** 3
def squaredPower(number):
    return number ** 2

def calculate(list_to_work, function):
    for item in list_to_work:
        yield function(item)

def reportFormat(format_type):
    def decorator(function):
        def wrapper(*args, **kwargs):
            data = function(*args, **kwargs)
            return data + format_type
        return wrapper
    return decorator


print("1:", list(fibonaci(0, 100)))
print("2:", list(addLists([1, 3, 4, 2], [8, 3, 5, 9])))
nums = [1, 2, 3, 4, 5]
print("3:", list(calculate(nums, squaredPower)))