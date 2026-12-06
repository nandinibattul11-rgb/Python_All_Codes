class MyClass:
    def __init__ (self, name):
        self.name = name
    def greet(self):
        print("Hello, " + self.name + "!")

obj = MyClass("Nandini")
# Accessing attributes and calling methods of the object
print("Object created! object name ",obj.name)
print("\nCalling greet function through object \n ")
obj.greet()