class myClass:
    # privatw variable
    __privateVar = 27
    # private method
    def __privMeth(self):
        print("Iim inside class myClass")
    # Function to print value of private variable 
    def hello(self):
        print("Private Variable value: ", myClass.__privateVar)
    # Object creation and method call
foo = myClass()
foo.hello()
foo._myClass__privMeth()  