import mymodule as mm

print("Module functions:", dir(mm))
print("Author:", mm.AUTHOR)
print("Factorial of 5:", mm.myfactorial(5))
print("Index of 3:", mm.myindex([1, 2, 3, 4], 3))
print("Sorted list:", mm.mysort([5, 3, 1, 4]))
print(mm.__name__)



import sys
print(sys.path)



import importlib

importlib.reload(mm)
mm.new_function()

