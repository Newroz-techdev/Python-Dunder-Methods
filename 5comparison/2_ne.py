# Learn how we did it in __eq__(self, other)

#in python __ne__ is a special magic(dunder)method used implement 
# the "not equal"(!=)comparison opreator.when you copare two objects 
# using x != y python automatically triggers x.__ne__(y)



#Example --1--
class Paintcolor:
    def __init__(self,name):
      self.name=name
      
    def __ne__(self,other):#so here will compare vlaue if are not same
        return self.name != other.name
    
    def __eq__(self,other):#and here compare value if are same
        return self.name == other.name
    
color1=Paintcolor("ocean Blue")
color2 =Paintcolor("Sunset Gold")

print("\nExample ---2---")
print(color1 != color2)
print(color1==color2)




#Example --2--
class PaintColor:
    def __init__(self, name):
        self.name = name
        
    def __eq__(self, other):#how we did it in __eq__(self, other)
        return self.name == other.name #here we check if it is same value or no give False

    def __ne__(self, other):
        return not self.__eq__(other)  # and FAlse come here and because of not ---> will become --> True
    
color1=Paintcolor("ocean Blue")
color2 =Paintcolor("Sunset Gold")

print("\nExample ---2---")
print(color1 != color2)#True this both object not eqal

