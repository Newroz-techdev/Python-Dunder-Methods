# implement the __del__ dunder method and explain to use 
# see https://www.geeksforgeeks.org/python/python-__delete__-vs-__del__/

#Definition:
#'__del__' is a special method in Python called destructor.
#It is automatically called when an  reference to anobject is deleted and than this delet ir from memory 
# mean the object garbage collected.

#'del' is used to remove a reference to an object (variable, attribute, list item, or dictionary key).
#It does not delete the actual class or function definition.

#Garbage Collector:Is is deleteing the object from memory when there are no more references to it,
# and clean up the memoryfrom unsed things

#reference: mean the name of object so  python can call object by  this name inside memory.



# ==========================================
# __del__ Example (Instance Destructor)
# ==========================================
#Note:(Instance Destructor) it is just (technical) documentation  name for __del__
#example --1--:
class Example():
    def __init__(self):
        print("Example Instance.")
    def work(self):
        print("My name is Newroz")
    def __del__(self):
        print("Destructor called,Example deleted")#This will be called when the reference to the object is deleted.
    def __str__(self):
        return "Example object"
obj =Example()
print(obj)
del obj




#'__delete__' is a special method used in descriptors.
#It is called automatically when an attribute is deleted using del obj.attr.
#It does not delete the whole object.


# ==========================================
# __delete__ Example (Descriptor Attribute Deletion)
# ==========================================

#Note:(Descriptor Attribute Deletion) it is just (technical) documentation  name for  __delete__
#Example --2--:

class Example(object):
    # Initializing
    def __init__(self):
        print("Example Instance.")
    # Calling __delete__
    def __delete__(self, instance):#It only works in descriptors (when we delete attributes inside a class).
        print ("Deleted in Example object.")

class Foo(object):
    exp = Example()
# Driver's code
f = Foo()
del f.exp   #It deletes the attribute exp inside Foo

#The compare between __del__ and __delete__
'''
Feature	       __del__	                    __delete__
Works on	    -whole reference object	     -attribute inside class
Triggered by	-del obj	                 -del obj.attr
Purpose     	-destroy object	             -control attribute deletion
Type	        -destructor	                 -descriptor method
'''
'''
 del obj = request to remove anything
 __del__ = runs when reference object is destroyed and the garbage collector clear it from memory
 __delete__ = runs when a class attribute is deleted (descriptor)
'''


#Example --3--
class Name:
    def __get__(self, instance, owner):#here advanced but I want to show you how delete attrbuit by used __delte__
        return instance.__dict__.get("_name")

    def __set__(self, instance, value):
        instance.__dict__["_name"] = value

    def __delete__(self, instance):
        print("Deleting name...")
        del instance.__dict__["_name"]


class Person:
    name = Name()

    def __init__(self):
        self.name = "nour"


p = Person()

print(p.name)   # nour

del p.name      # calls __delete__()

#print(p.name) --> # but that attribute was deleted and no longer exists so will give error but the object p still exists 



#summary:
#__del__ controls what happens when an  reference to an object is deleted.

#__delete__ controls what happens when an attribute is deleted.