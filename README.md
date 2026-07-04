### Definition

Python magic (dunder) methods are special methods with double underscores __ that enable operator overloading and custom object behavior
We all know that all python types (int, float, str, tuple, list etc...) are actually class which extends object. All classes in python implicitly (indirectly)
extends object class 
If I want to change the behavior of int class type I can override any method but first I need to know what attribute and method I have in int 
>> print(dir(int))

['__abs__', '__add__', '__and__', '__bool__', '__ceil__', '__class__', '__delattr__', '__dir__', '__divmod__', '__doc__', '__eq__', '__float__', '__floor__', '__floordiv__', '__format__', '__ge__', '__getattribute__', '__getnewargs__', '__getstate__', '__gt__', '__hash__', '__index__', '__init__', '__init_subclass__', '__int__', '__invert__', '__le__', '__lshift__', '__lt__', '__mod__', '__mul__', '__ne__', '__neg__', '__new__', '__or__', '__pos__', '__pow__', '__radd__', '__rand__', '__rdivmod__', '__reduce__', '__reduce_ex__', '__repr__', '__rfloordiv__', '__rlshift__', '__rmod__', '__rmul__', '__ror__', '__round__', '__rpow__', '__rrshift__', '__rshift__', '__rsub__', '__rtruediv__', '__rxor__', '__setattr__', '__sizeof__', '__str__', '__sub__', '__subclasshook__', '__truediv__', '__trunc__', '__xor__', 'as_integer_ratio', 'bit_count', 'bit_length', 'conjugate', 'denominator', 'from_bytes', 'imag', 'is_integer', 'numerator', 'real', 'to_bytes']

Now I would like to override add in int  so I extend the int class as below and implement my own __add__ (Dunder) method

```
class MyInt(int):
    def __add__(self, other):
        return super().__add__(other) + 1
    
    def __abs__(self):
        return 0 # This will override the behavior of the abs() function for instance of MyInt class, so when you call abs() on an instance of MyInt, it will return 0 instead
x = MyInt(5)
y = MyInt(10)
print(x + y)  # Output: 16 # You can see that it added 1 to the result of the addition of x and y, which is 15, so the final result is 16.
              # I have overridden the __add__ method
print(abs(x))  # Output: 0 # You can see that it returned 0 instead of the absolute value of x, which is 5. I have overridden the __abs__ method

# The abs(x) function is a built-in function in Python that returns the absolute value of a number. When you call abs(x), 
# it will check if the class of x has an __abs__ #method defined, and if it does, it will call that method to get the absolute value. 
# In this case, since we have overridden the __abs__ method in the MyInt class to return  0, when we call abs(x), it will return 0 instead of the actual absolute value of x.

```

Example of source code for int datatype class  just to show the Dunder methods 
You see the "..." or the Ellipsis which means the code can compile and will be completed later

```
class int:
    @overload
    def __new__(cls, x: ConvertibleToInt = 0, /) -> Self: ...
    @overload
    def __new__(cls, x: str | bytes | bytearray, /, base: SupportsIndex) -> Self: ...
    def as_integer_ratio(self) -> tuple[int, Literal[1]]: ...
    @property
    def real(self) -> int: ...
    @property
    def imag(self) -> Literal[0]: ...
    @property
    def numerator(self) -> int: ...
    @property
    def denominator(self) -> Literal[1]: ...
    def conjugate(self) -> int: ...
    def bit_length(self) -> int: ...
    def __add__(self, value: int, /) -> int: ...
    def __sub__(self, value: int, /) -> int: ...
    def __mul__(self, value: int, /) -> int: ...
    def __floordiv__(self, value: int, /) -> int: ...
    def __truediv__(self, value: int, /) -> float: ...
    def __mod__(self, value: int, /) -> int: ...
    def __divmod__(self, value: int, /) -> tuple[int, int]: ...
    def __radd__(self, value: int, /) -> int: ...
    def __rsub__(self, value: int, /) -> int: ...
    def __rmul__(self, value: int, /) -> int: ...
    def __rfloordiv__(self, value: int, /) -> int: ...
    def __rtruediv__(self, value: int, /) -> float: ...
    def __rmod__(self, value: int, /) -> int: ...
    def __rdivmod__(self, value: int, /) -> tuple[int, int]: ...
    @overload
    def __pow__(self, x: Literal[0], /) -> Literal[1]: ...
    @overload
    def __pow__(self, value: Literal[0], mod: None, /) -> Literal[1]: ...
    @overload
    def __pow__(self, value: _PositiveInteger, mod: None = None, /) -> int: ...
    @overload
    def __pow__(self, value: _NegativeInteger, mod: None = None, /) -> float: ...
    # positive __value -> int; negative __value -> float
    # return type must be Any as `int | float` causes too many false-positive errors
    @overload
    def __pow__(self, value: int, mod: None = None, /) -> Any: ...
    @overload
    def __pow__(self, value: int, mod: int, /) -> int: ...
    def __rpow__(self, value: int, mod: int | None = None, /) -> Any: ...
    def __and__(self, value: int, /) -> int: ...
    def __or__(self, value: int, /) -> int: ...
    def __xor__(self, value: int, /) -> int: ...
    def __lshift__(self, value: int, /) -> int: ...
    def __rshift__(self, value: int, /) -> int: ...
    def __rand__(self, value: int, /) -> int: ...
    def __ror__(self, value: int, /) -> int: ...
    def __rxor__(self, value: int, /) -> int: ...
    def __rlshift__(self, value: int, /) -> int: ...
    def __rrshift__(self, value: int, /) -> int: ...
    def __neg__(self) -> int: ...
    def __pos__(self) -> int: ...
    def __invert__(self) -> int: ...
    def __trunc__(self) -> int: ...
    def __ceil__(self) -> int: ...
    def __floor__(self) -> int: ...
    
    def __getnewargs__(self) -> tuple[int]: ...
    def __eq__(self, value: object, /) -> bool: ...
    def __ne__(self, value: object, /) -> bool: ...
    def __lt__(self, value: int, /) -> bool: ...
    def __le__(self, value: int, /) -> bool: ...
    def __gt__(self, value: int, /) -> bool: ...
    def __ge__(self, value: int, /) -> bool: ...
    def __float__(self) -> float: ...
    def __int__(self) -> int: ...
    def __abs__(self) -> int: ...
    def __hash__(self) -> int: ...
    def __bool__(self) -> bool: ...
    def __index__(self) -> int: ...
    def __format__(self, format_spec: str, /) -> str: ...

    ```

In java we all know all classes extends Object class 
so I can override the hashCode or  the equal method in java as well. 
## Newroz Give an example of a java class which overirde equal with a .md code formatter as above 
In python we can do the same but also we have dunder methods for already defined classes or class types so we can override them
see this as an example  https://www.geeksforgeeks.org/java/overriding-equals-method-in-java/


```
class Person {
    private String name;

    public Person(String name) {
        this.name = name;
    }

    // Override equals method
    @Override
    public boolean equals(Object obj) {

        if (this == obj) {
            return true;
        }

        if (!(obj instanceof Person)) {
            return false;
        }

        Person person = (Person) obj;

        return this.name.equals(person.name);
    }
}

public class Main {
    public static void main(String[] args) {

        Person p1 = new Person("Ahmed");
        Person p2 = new Person("Ahmed");

        if (p1.equals(p2)) {
            System.out.println("Same person");
        } else {
            System.out.println("Different person");
        }
    }
}
```
## Newroz: see how the .md file formatter works 
visit https://markdownlivepreview.com/ 
see tutorial https://www.geeksforgeeks.org/html/introduction-to-markdown/
Markdown is a tool used to write README files in a clean and readable way. It helps us format text and code in and organized way



## Newroz show in python who to extends str class and override the __eq__ method  to make it clear
From stackoverflow i found this question

3

In my app, I want all my datetime.__str__() to return differently to the default. Is it ok to simply inherit and overwrite the method?

class datetime(datetime): 
    def __str__(self):
        return self.strftime('%d-%m-%y %H:%M:%S')
Any advice would be great.

He write class name wrong  
class MyDateTime(datetime):

    def __str__(self):
        return self.strftime("%d-%m-%y %H:%M:%S")
# ## # ## # ##  # ## #
The right code 
from datetime import datetime

class MyDateTime(datetime):#class inherts from  datetime
    def __str__(self):
        return self.strftime("%d-%m-%y %H:%M:%S") #strtime:convert datetime to string

d = MyDateTime.now()
print(d)


#Example --2--
class CaseInsensitiveStr(str):

    def __eq__(self, other: object) -> bool:
        # Check if the other object is an instance of str or its subclasses
        if isinstance(other, str):
            # Compare both strings in lowercase
            return self.lower() == other.lower()
        
        # Return NotImplemented if the types cannot be compared
        return NotImplemented



# Create instances of our custom class
string1 = CaseInsensitiveStr("Python")
string2 = CaseInsensitiveStr("PYTHON")
string3 = CaseInsensitiveStr("Java")

print(f"'{string1}' == '{string2}':", string1 == string2)

print(f"'{string1}' == 'python':", string1 == "python")

print(f"'{string1}' == '{string3}':", string1 == string3)

# Test inheritance (True) - It still behaves like a normal string
print(f"Is instance of str:", isinstance(string1, str))
print(f"Uppercase method test:", string1.upper())

https://www.geeksforgeeks.org/python/dunder-magic-methods-python/
