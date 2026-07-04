# see __sub__(self, other) method, which is a dunder method in
# Python that is used to define the behavior of the subtraction operator (-) 
# for instances of a class. When you use the - operator on two instances of
# a class that has the __sub__ method defined, 
# it will call that method to get the result of the 
# subtraction operation. The __sub__ method should return a new instance of the class 
# that represents the difference between the two original instances.


#Example
class Wallet:
    def __init__(self,cash):
        self.cash=cash
    def __sub__(self,other):
        return Wallet(self.cash - other.cash)
wallet1=Wallet(50)
wallet2=Wallet(20)
remainig_wallet=wallet1 - wallet2
print(remainig_wallet.cash)


############
