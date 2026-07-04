# see https://www.geeksforgeeks.org/python/python-hash-method/

# Try to give many examples of using the __hash__ dunder method 
# in Python, which is a special method that is used to define the hash value of an object.
 
# The hash value is an integer that is used to identify the 
# object in a hash table, such as a dictionary or a set.


# The __hash__ method should return an integer that represents the hash value of the object.


# Newroz Try to understand why we have a has value for an object and how it is
# used in Python, and how you can use the __hash__ method to define the hash value of your own objects.


#  This is important because it allows you to use your objects as keys in dictionaries
# or as elements in sets, which are data structures that rely on hash values to store and
# retrieve data efficiently.


# See 
#what mean hash : The hash ()function in python returns an integer hash value for an object


#Example -1-
print(hash(10))
print(hash('python'))
#hash give it number like ID to when we python search it fast because computer don't just understand number 
## 2. Computers process numbers much faster than strings/text.
### 3 and 10 don't changed because  unique and pyhton can find it fast
##################################
#Example ---2---
t= (1,2,3)
l=[1,2,3]
print("\nEXample ---1---")
print(hash(t))
#print(hash(l))
#hash(t)works because tuples are immutble --> mean this the progtamer can't add or change anything tuples so that hash can make for it ID Python can safely create a hash value
##hash(l)fails because lists are mutable and not hashable --> this fail because the progamer change it  Hash needs a fixed value, so Python does not allow hashing mutable objects like lists or dicts


#Example --3--
class Emp:
    def __init__(self,name,eid):
        self.name=name
        self.eid=eid
        
  #  def __eq__(self,other):
 #      return self.name == other.name and self.eid == other.eid #it's compare if both same return True
 
    def __hash__(self):
        return hash((self.name,self.eid))
    
#We use __eq__ with hash here to check and compare the value of object 
e1=Emp("Amit",101)
e2=Emp("Amit",101)

print("\nEXample ---2---")
print(hash(e1))#Now python know this two objects have same 
print(hash(e2))
print(e1 == e2)#when we don't  use __eq__ python can't compare objects and will give False until they have same value
#The __eq__ method teaches Python to compare employees by their internal data
# (name and ID) instead of their memory locations,
# while the __hash__ method
# blends this data into a single digital fingerprint to prevent duplicates in smart collections.
