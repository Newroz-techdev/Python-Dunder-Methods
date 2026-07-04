# see __truediv__(self, other) method, which is a dunder method in Python that is used to 
# define the behavior of the true division operator (/) for instances of a class. 

# When you use the / operator on two instances of a class that has
# the __truediv__ method defined, it will call that method to get the result of
# the true division operation. The __truediv__ method should return a new instance of 
# the class that represents the quotient of the two original instances.

#Example
class Distance:
   def __init__(self,meters): 
     self.meters =meters
   def __truediv__(self,divisor):
       
       return Distance(self.meters/divisor)
marathon=Distance(15.0)
halfway=marathon/2
print(halfway.meters)

#without __truediv__ python don't know how divide two objects and it's give erorr
#so when we use __truediv__ this made our program didvide  two objects