# myscript.py

def myFunction():
    print("The value of __name__ is:", __name__)

def main():
    print("Inside main() function")
    myFunction()

# This part checks how the file is being run
if __name__ == "__main__":
    print("Running myscript.py directly...")
    main()
else:
    print("myscript.py has been imported as a module.")
