print("Hello World")

# INT
x= 20
print(type(x))
# Float
# String
# Lists
# Tuples(are immutaable)

# String Operation
# lENGH OF STRING


# PHYTHON NUMBERS
# int
num=5
print(type(num))
# Floating points

# CONVERSION
a="234"
type(a)
a=int(a)
a=float(a)

# FUNCTIONS
x=-7.5
print(abs(x))

import math
a= 5
print(math.exp(a))
print(math.sqrt(9))

max(1,34,34,2,98)
print(max)
# min to works the same way


# LISTS IN PYTHON
num=[2,4,6,8]
print(num)

letter=['a','b','c']
print(letter)




mix=[1,4,3,2,"simplilearn",'a','b']
print(mix)

# METRICS
mat=[(1,2),('a','b')]
print(mat)


# ACCESS ELEMENT IN LISTS
print(mix[-1])
print(mix[4])
print(mix[2:5])
print(mix[::3])
print(mix[:1])

# operations on list
z=[0]*100
print(z)
# Concatenating
print(num)
print(letter)
conc=letter+num

# UNPACKING
var=list("hey you")
print(var)


print(num)

one,*other=num
print(one)
print(other)
# Lists work with the square braces.

# Methods
print(num)
# APPEND METHOD(ADDING NUMBERS TO THE END)
num.append(8)
print(num)
# EXTEND(TO ADD LISTS TO LISTS)
print(num)
num.extend(letter)
print(num)
# INSERTS(To put inside values)
print(num)
num.insert(3,'$')
print(num)
# REMOVE METHOD


var=['a','b','f','g']
var.sort()
print(var)


# BUILT-IN FUNCTION WITH FUNCTIONS
x=[4,8,9,5,9]
len(x)
print(x)
min(x)
print(x)
max(x)
print(x)
sum(x)
print(x)

# TUPLES(IMMUTABLE)
emp=()
print(type(emp))

city= ("Accra",)
print(type(city))
city=("Accra","Kumasi","Koforidua")
print(city)

list1=[1,2,3,4]
tuple=(1,3,5,7,9)
list1.append(5)
print(list1)

print(city)
city[1]
print(city)
city[1]
print(city)
# CONCATENATION
print(city)
num=(1,2,3,4,5,6,8)
print(city+num)
# NESTING
nest=(city,num)
print(nest)
# REPETITION
rep=("PYTHON",)*5
print(rep)
# TUPLE SLICING
print(num)
num[1:4]
print(num)
