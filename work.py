class Employee:
    def __init__ (self):
        print("Empolyee created")
    def __del__ (self):
        print("Empolyee deleted")
def createobject ():
    print("Fuction called")
    obj=Employee()
    print("Object created.")
    return obj
print("Program started.")
obj=createobject()
print("Program eneded.")