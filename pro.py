# UNPACKING
num=(2,4,6,7)
print(num)

# Deleting A Tuple
# BUILT IN FUNCTION

num1=(3,6,9,10)
num1.count(2)
len(num1)

#CONVERTING LIST TO TUPLE
value1=[1,2,3,4,5]
print(type(value1))

value2=[tuple(value1)]
print(value2)


# NESTING TUPLES IN LIST
value3=[(1,4,2,3),(4,5,6)]
print(value3)
value3.append((7,9,0))
print(value3)
# The remove function using tuple
value3.remove((1,4,2,3))
print(value3)

# NESTING LIST WITHIN TUPLE
value4=(["Prince","Walker"],['f','b','c'])
print(value4)

# Strings In python
stg="Simplilearn"
print(type(stg))
for i in stg:
    print(i)
    # String Slicing
    print(stg[0:4])
    print(stg.upper())
# Findind
print(stg.find('S'))
# SPLIT METHOD
print(stg.rpartition("0"))
# CONCATENATING
stg2="Good"
stg3="Morning"
stg4 ="All"
value="{},{},{}".format(stg2,stg3,stg4)
print(value)

# Python Dictionaries Sets
# Dictionary is an unordered collection of data stored of key and value
