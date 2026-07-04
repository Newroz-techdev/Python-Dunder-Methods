#Newroz implement the __trunc__ dunder method and explain to use 
# see https://www.geeksforgeeks.org/python/__trunc__-in-python/ here this link didn't work
#https://www.geeksforgeeks.org/python/g-fact-35-truncate-in-python/


#Definition:
#trunc: '__trunc__' simply changes it to an integer by chopping off the decimal part, effectively rounding it toward zero.
#__trunc__: it's  a special; method that tells python how to handle math.trunc( for a custom object)

#fractional: The part of a number that comes after the decimal point (like .75 in 4.75).


#Example 
import math #import math library to use calclute tools
class Custom:
    def __init__(self,value):
           self.value=float(value)
    def __trunc__(self):#when math.trunc(object)is called,python automatically executes object.__trunc__().inside the method and self chaned to maserment
        return math.trunc(self.value)#trunc inside math library remove fractional part .
measurement=Custom(-4.9)
print(math.trunc(measurement))     