import time
def showArgs(func):
    def wrapper(*args, **kwargs):
        if(not args and not kwargs):
            print("this function has no arguments")
        else:
            all_args = list(args) + [f"{k}={v}" for k, v in kwargs.items()]
            print(f"arguments: {all_args}")
        return func(*args, **kwargs)
    return wrapper


def log_time(func):
    def wrapper(*args, **kwargs):
        print(f"Початок: {time.strftime('%Y-%m-%d %H:%M:%S')}")
        result = func(*args, **kwargs)
        print(f"Завершення: {time.strftime('%Y-%m-%d %H:%M:%S')}")
        return result
    return wrapper

def nMultiply(n):
    def decorator(func):
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs) * n
        return wrapper
    return decorator
