def error_name(func) -> str:
    try:
        func()
    except Exception as e:
        return e.__class__.__name__
    else:
        return 'OK'
def divide_by_zero():
    try:
        result = 1 / 0
    except ZeroDivisionError:
        print("ZeroDivisionError")
def bad_number():
    try:
        str_int = int("abc")
    except ValueError:
        print("ValueError")
def fine():
    print ("OK")


if __name__ == "__main__":
    print(error_name(divide_by_zero))  # ZeroDivisionError
    print(error_name(bad_number))  # ValueError
    print(error_name(fine))  # OK
