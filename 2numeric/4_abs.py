# Newroz the example does not exist but if you have extend int class and
# implement the __abs__ method, you can change the behavior of the abs() 
# function for instances of that class. The __abs__ method is a special
# method in Python that is called when you use the abs() function on an 
# instance of a class. By overriding this method, you can define how the 
# abs() function should behave for instances of your class.
#Defination:
#abs:if it is negative,drop the minus sign and make it posative
#if it is already positive,keep it positive.
# A complex number
print(abs(-7))
complex_number = (3 - 4j)#it is complex example
print('Absolute value or Magnitude of complex is:', abs(complex_number))#explain this is the magnitude of the complex number, which is calculated using the formula sqrt(real_part^2 + imaginary_part^2). In this case, the real part is 3 and the imaginary part is -4, so  the magnitude is sqrt(3^2 + (-4)^2) = sqrt(9 + 16) = sqrt(25) = 5.0.

'''
class HalfAbs():
    def __init__(self,value):
        self.value=value

    def __abs__(self):
        return abs(self.value)/2
result=HalfAbs(-22)

print(abs(result))
a=3
a=a+result
print(a) so here will give error cause python dosen't know object is nubmber '''
class HalfAbs(int):#"HalfAbs inherits from int, so HalfAbs objects behave like integers."
    

    def __init__(self,value):
        self.value=value

    def __abs__(self):
        return abs(self.value)/2
result=HalfAbs(-22)#Only objects created from HalfAbs become integer

print(abs(result))
a=3
a=a+result
print(a)