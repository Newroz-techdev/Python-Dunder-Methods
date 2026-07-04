# see https://www.geeksforgeeks.org/python/round-function-python/ and example of using the round() function in Python, 
# which is a built-in function that rounds a number to a specified number of decimal places. 


#Definition
#round: the built-in round( function in python is a tool used to shorten  a number  to a specific number of  decimal places)
# The round() function takes two arguments: the number to be rounded and the number of decimal places to round to (optional). If the second argument is not provided, it defaults to 0, which means that the number will be rounded to the nearest integer.

#Example
import math
print(round(4.2)) #if the number fractional is biger or eqal than 5 round increase the decimal number by 1 and if no it will stay same numbeer just remove fractional
print(round(5/3))
n=45.6
print(round(n))#round(n) rounds 45.6 to the nearest integer, which is 46.
#########
#round() with ndigits
'''ndigits: mean How many number you want keep after decimal point 
round(number,ndigits)
)
'''
#ex
print("The result")
print(round(5.345,2))
print(round(2.665, 2))#round(2.665, 2) rounds to two decimal places and returns 2.67.
print(round(2.676, 2))
print(round(2.673, 2))#round(2.673, 2) keeps the second decimal unchanged because the next digit is less than 5.
g=5.3
print(math.floor(g))#floor: it give same number  and remove fractional part
print(math.ceil((g)))#ceil :give bigger mean add 1 to the number and remove fractional part
print(math.ceil(6.44))
