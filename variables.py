name = 'sneha' # String
age = 32 # Int 
weight = 60.03 # float
is_Mother = True #boolean
print("My name is : ",name,"My age and weight is ",age,weight,"I am married and is a mother: ",is_Mother)

name1 = input("My name is :")
age1 = int(input("my age : "))

'''List - Lists are similar to arrays found in other languages. They are an ordered and mutable collection of items.
 It is very flexible as items in a list do not need to be of the same type.'''
a = [1,2,3]

print(a[0])
print(a[2])

print(a[-1])

print(type(age)) #type

'''Tuple - Tuple is an ordered collection of Python objects. The only difference between a tuple and a list is that tuples are immutable.
 Tuples cannot be modified after it is created.'''
tup = ()

tup1 = ('learn','fact','read') 
print("tuple value : ",tup1[2])

''' set -  Set is an unordered collection of data types that is iterable, mutable, and has no duplicate elements.
'''
set = set(["Love","Love","u"])
print(set)
for i in set :
    print(i)

    
'''dictonary - A dictionary in Python is a collection of data values, used to store data values like a map
Key-value is provided in dictionary to make it more optimized. Each key-value pair in a Dictionary is separated by a colon : ''' 
d = {1: 'geek',2:'me'}    
d1 = dict({1: 'geek',2:'me','Love':'Valentine'})

print(d1)
print(d1['Love'])
print(d1.get(2))

