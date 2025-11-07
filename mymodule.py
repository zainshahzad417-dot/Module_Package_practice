AUTHOR = 'Muhammad Zain'
BATCH = 2024

def myfactorial(num):
    if num == 0 or num == 1:
        return 1
    result = 1
    for i in range(2, num + 1):
        result *= i
    return result

def myindex(numbers, no):
    for i in range(len(numbers)):
        if numbers[i] == no:
            return i
    return -1

def mysort(numbers, inplace=False):
    if inplace:
        numbers.sort()
        return numbers
    else:
        new_list = numbers.copy()
        new_list.sort()
        return new_list

def new_function():
    print("This is new function")