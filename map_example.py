from functools import reduce     #used for reduce function

#Map Example

l = [1,2,3,4,5,6]

square = lambda x: x*x
sqlist = (map(square, l))
print(list(sqlist))

#Filter Example

def even(l):
    if l % 2 == 0:
        return True
        return False
onlyeven = filter(even, l)
print(list(onlyeven))

#Reduce Example

def sum(a, b):
    return a+b
print(reduce(sum, l))

#using reduce function to multiply all the elements of the list
def multiply(a, b):
    return a*b
print(reduce(multiply, l))


#another way to do reduce function using lambda function
mul = lambda a,b: a*b
print(reduce(mul, l))