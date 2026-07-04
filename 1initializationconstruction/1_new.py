'''
The general syntax for __new__ method is as follows:


Syntax
class ClassName:

    def __new__(cls, *args, **kwargs):

        # Custom instance creation logic

        instance = super(ClassName, cls).__new__(cls, *args, **kwargs)

        return instance

Parameters:

cls : The class itself.
*args : Positional arguments passed to __new__ .
**kwargs : Keyword arguments passed to __new__ .
Return Value:

Must return an instance of the class (cls) or another class.
If __new__ returns an object of another type, __init__ will not be called.
'''
# simple example of __new__ method to show how it works and how it is different
# from __init__ method. The __new__ method is called before the __init__ method,
# and it is responsible for creating and returning a new instance of the class. 
# The __init__ method is called after the instance has been created, and it 
# is responsible for initializing the instance with any necessary attributes or values.
class A:
    def __new__(cls): # No args or kwargs are passed to the __new__ method, so it will only create an instance of the class A without any additional arguments. This is a simple example to show how the __new__ method works, and how it is different from the __init__ method. The __new__ method is responsible for creating the instance of the class, while the __init__ method is responsible for initializing the instance with any necessary attributes or values.
        print("Creating instance")
        return super(A, cls).__new__(cls)
    
    def __init__(self):
        print("Initializing instance")

A()
'''
class B:
    def __new__(cls, *args, **kwargs): # I am saying the constructor of the class B can take any number of positional and keyword arguments, and I am passing those arguments to the super() function to create an instance of the class. This allows me to create an instance of the class B with any number of arguments, and I can also use those arguments in the __init__ method to initialize the instance. 
        print("Creating instance of B")
        return super(B, cls).__new__(cls, *args, **kwargs)
    
    def __init__(self, *args , **kwargs):
        print("Initializing instance of B")
        self.arg1 = args[0] if len(args) > 0 else None
        self.arg2 = args[1] if len(args) > 1 else None
        self.keyword_arg1 = kwargs.get('keyword_arg1')
        self.keyword_arg2 = kwargs.get('keyword_arg2')

b = B(1, 2, keyword_arg1='hello', keyword_arg2='world') # You see I have passed some positional and keyword arguments to the constructor of the class B, and those arguments are passed to the __new__ method, which creates an instance of the class B, and then the __init__ method is called to initialize the instance with those arguments. The output will show that the instance of the class B is created and initialized with the provided arguments.
'''