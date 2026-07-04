# see https://www.geeksforgeeks.org/python/python-__lt__-magic-method/
# Add more examples and explain more 




#Example --1--
import time
class ObjectCreationTime(object):
    def __init__(self, objName):
        self._created = time.time()#mean computere give time 'secound' from 1970  until this moment
        self._objName = objName

    def __lt__(self, other):
        print('Creation Time:\n'
              '% s:% f\n % s:% f' %(self._objName, self._created,# '% s:% f\n % s:% f this old version of python
                                 other._objName, other._created))
        return self._created < other._created

    def __gt__(self, other):#__gt__: mean greatar than work when we wrote this sign '>'
        print('Creation Time:\n'
              '% s:% f\n % s:% f' %(self._objName, self._created,
                                 other._objName, other._created))
        return self._created > other._created

obj1 = ObjectCreationTime('obj1')
obj2 = ObjectCreationTime('obj2')

print("\nExample ---1---")
print(obj1 < obj2)
print(obj1 > obj2)





###Example --2--
class GFG:
    def __lt__(self, other):#__lt__: it  mean 'less than' whwn we write this sign < this function work is for make class compare objects with < opreator 
        return "yes"
    
obj1 =GFG()
obj2 =GFG()

print("\nExample ---2---")
print(obj1 < obj2)
print(type(obj1 < obj2)) #we just return yes so that type of 'yes' is 'str'





'''
##Example --3--
class GFG2:
    def __int__(self,Marks):
        self.Marks=Marks
student1_marks=GFG2(90)
stufents2_marks=GFG2(88)
print("\nExample ---3---")
print(student1_marks < stufents2_marks) This will give erorr cause we don't use __lt__
'''





#Example --4--
class GFG:
    def __init__(self,Marks):
        self.Marks =Marks
    def __lt__(self,marks):
        return self.Marks < marks.Marks#here we wrote the comaration so that this will work 
student1_marks =GFG(90)
student2_marks=GFG(88)
print("\nExample ---4---")

print(student1_marks < student2_marks)#90 greater than 88 so that False
print(student2_marks < student1_marks)#88 less than 90 so that will give True 