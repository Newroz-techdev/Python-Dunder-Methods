# You need to search and find and learn about the __ge__(self, other) method, which is a dunder method in Python that is used to define the behavior of the greater than or equal to operator (>=) for instances of a class.
# When you use the >= operator on two instances of a class that has the __ge__ method defined, it will call that
# method to get the result of the comparison operation.
#Example --1--
class Geekstudent:
    def __init__(self,name,score):
        self.name=name
        self.score=score  
        
    def __ge__(self,other):#when we write >= sign this dunder method will work __ge__ and start to compare objects 
        if isinstance(other,Geekstudent):#to checks the type othere is same  Geeksstudent mean it is student too
            return self.score >= other.score
        
        return NotImplemented
    
student1 =Geekstudent("Ankit",95)
student2=Geekstudent("Rohit",88)
student3=Geekstudent("sanjay",95)

print("\nEXample ---1---")
print(f"Is Ankit's score >= Rohit's score? {student1>=student2}")
print(f"Is Rohit's score >= sanjay's score? {student2>=student3}")
print(f"Is Ankit's score >= sajay's score? {student1>=student3}")
   
   
   
   
#Example --2--
from functools import total_ordering#WOw amazing tool insted i  write all lt and le and all this tool automatculy cdo all comape opreation
@total_ordering
class Students:
    def __init__(self,cgpa):
        self.cgpa=cgpa
    #def __gt__(self,other):#see here i made it comment but still i can compare gt and lt and all because of @total_ordering it will automatically do all the comparison operation if we write one of them
     #   return self.cgpa > other.cgpa
    def __lt__(self,other):
        return self.cgpa < other.cgpa
    
    def __eq__(self,other):
        return self.cgpa == other.cgpa
    
    def __le__(self,other):
        return self.cgpa <= other.cgpa
    
    def __ge__(self,other):
        return self.cgpa >= other.cgpa
    
    #def __ne__(self,other):
     #   return self.cgpa != other.cgpa
Arjun =Students(8.6)
Ram=Students(7.5)

print("\nEXample ---2---")
print(Arjun.__lt__(Ram))
print(Arjun.__le__(Ram))
print(Arjun.__gt__(Ram))#here autamtic will work cause this functools, @total_ordering
print(Arjun.__ge__(Ram))
print(Arjun.__eq__(Ram))
print(Arjun.__ne__(Ram))
#total_ordering

# This imports a helper called total_ordering from Python’s functools module.

# Its job is to simplify writing comparison methods in a class.

#Instead of manually defining all comparison operators, it helps generate the missing ones automatically.

#@total_ordering

# This is a decorator.

# It tells Python:

#“I will define only some comparison methods, and you automatically fill in the rest.”
#NOTE
'''
I was trying this tools for * and - and give me error

The error is not related to @total_ordering.

In fact, @total_ordering has nothing to do with multiplication or subtraction.

What @total_ordering is for

@total_ordering only helps with comparison operators such as:

<
<=
>
>=
==
!=
'''
