# see https://www.geeksforgeeks.org/python/python-dir-function/



#Example --1--  dir()
def my_func(a,b):
    return a+b
print("\nEXample ---1---")
print(dir())#It's show list all things python create hidden like cached,and any function and variabale we create



#Example  --2--
import random
import math
print("\nEXample ---2---")
print(dir())#here will  give us list of and  hidden namespace(scope) and current function variabale not tools inside module



#Example --2--
print("\nEXample ---3---")

print("PRint attrubuite inside random")
print(dir(random))#here wil give you all attrbuite we can use it inside 'random module'




#Example --4--
geeks =["geeksforgeeks","gfg","computerScience"
        ,"Data Structures",
        "Algorithms"]

d ={}

print("\nEXample ---4---")
print(dir(geeks))#show all attrbuites and methods avaiable for a list
print(dir(d))#show all attrbuites and methode belong for dictionary




#EXample with __dir__
#__dir__
class Cart():
    def __dir__(self):#It's a special method allows us to customize list of attributes mean i can control what dir can givee in list  insted of show all normal dir  values it will show only what i want to show 
        return ['item','price','quantity']
    
c=Cart()

print("\nEXample ---5---")
print(dir(c))
