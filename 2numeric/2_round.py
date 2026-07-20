#Difination
#__round__: it is a special method that controls how the `round()` function behaves with instances of a custom class.

#Example: --1--
class SpecilNumber:
    def __init__(self,value):# 'value' is temporarily holding 4.6 right now
        self.value=value
    def __round__(self,ndigits=0):#by adding def __round__ you wrote a  cutom rule telling python: "whenver anyone uses the round( function on this nox ,round the number normally and then multiply the answer by 7)"
        return round(self.value,ndigits=2)*7#'''ndigits: mean How many number you want keep after decimal point round(number,ndigits)
num=SpecilNumber(4.5656) # so here  if 4.56'5'6 --> eqal or more than 5 will become like this  4.57 because ndigit until rake 2 number decimal
print("\nEXample ---1-- ")
print(round(num))



#Example: --2--
class SpecilNumber:
    def __init__(self,value):# 'value' is temporarily holding 4.6 right now
        self.value=value
    def __round__(self,ndigits=0):#by adding def __round__ you wrote a  custom rule telling python: "whenver anyone uses the round( function on this nox ,round the number normally and then multiply the answer by 3)"
        return round(self.value,ndigits)*3 #'''ndigits: mean How many number you want keep after decimal point round(number,ndigits)
num=SpecilNumber(4.5656) # so here  if  first number after point--> eqal or more than 5 will become like this  5.0 because ndigit =0
print("\nEXample ---2-- ")

print(round(num))

#How  __round works under the hood
#when you call the top level round(obj,ndigits) function,python delegates the exection  to obj.___round__(ndigits)(from stack overflow)
#now example from stack overflow
#Example --3--
class Vector:
    def __init__(self,x:float,y:float,z:float):#it's hint tell us what kind of data  the function expact
        self.x=x#attrbuite te for save number 
        self.y=y
        self.z=z
    def __repr__(self):#To show object without repr it will show you address objects
        return f"Vector({self.x},{self.y},{self.z})"
    def __round__(self,ndigits=None):
        return Vector(# we write here name of 'Vector' class to keep type object when we change value
            round(self.x,ndigits),# round:to give  round number mean nearest integer
            round(self.y,ndigits),
            round(self.z,ndigits)
            
        )
position=Vector(10.5678,-2.1345,0.8888)
rounded_fine=round(position,2)#give ndigits 2 --> mean how much number decimal you want to keep
rounded_whole=round(position)#ndigits = None i want just number before thee point
print("\nEXample ---3-- ")
print(rounded_whole)
print(rounded_fine)




