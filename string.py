# 1) Create a class named `IOString`.
class IOString:
    def __init__(self):
        self.str1=""
    def getstring(self):
        self.str1=input("Enter any string.")
    def print_String(self):
        print(self.str1.upper())
obj=IOString()
obj.getstring()
obj.print_String()
# b) Print the result.

# 5) Create an object of the class `IOString` and store it in `str1`.

# 6) Call the method `get_String()` using the object to read input from the user.

# 7) Call the method `print_String()` using the object to print the uppercase string