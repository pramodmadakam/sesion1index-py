#n=[1,2,3,4,5]
#if 3 in n:
#    n.remove(3)
# print(n)
#union, intersection, difference, symmetric difference
"""setA=set()
setB=set()
for i in range(1,16):
    if 15%i ==0:
        setA.add(i)

    if 10%i ==0 and i<=10:
        setB.add(i)
print(setA)
print(setB)
#union --->either in setA or setB (all elements)
print(setA|setB)
#intersection --->both in setA and setB (common elements)
print(setA & setB)
#difference---->in setA but not in setB (only in setA)
print(setA-setB)
#symmetric difference---->in setA or setB but not not in both (elements in either setA or setB but not in both)
print(setA^setB)
print(setA.union(setB))
print(setA.intersection(setB))
print(setA.difference(setB))
print(setA.symmetric_difference(setB))"""


#print(setA.isdisjoint(setB))
      

"""setA={1,2,3,4}
setB={1,2,3,4,5,6,7,8,9}
setC={4,5,6,7,8,9}
print(setC.isdisjoint(setA))
print(setB.issuperset(setA))
print(setB.issuperset(setA))
"""
#we can store different data types in a set.

"""setA={1,2,3,"hello"}
print(setA)
listA=[1,2,3,4,5,6,7,8,9]
setA=setA.union(listA)
print(setA)
"""


#tuples
#immutable
#we cannot change the elements of a tuple once it is created.
#we can access the elements of a tuple using indexing and slicing.


#packing and unpacking
"""tupleA=(1,2,3,4,5)
def is_prime(num):
    if num<=1:
        return False
    for i in range(2,int(num**0.5)+1):
        if num%i==0:return False
    return True
*a,=tupleA
primetuples=tuple(filter(is_prime,a))
print(primetuples)
print(type(primetuples))"""


#conditional statements
"""#conditinal statements
a=10
b=10
if a>b:
    print("a is greater than b")
elif(a==b):
    print("a is equal to b")
else:
    print("b is greater than a")
"""
#break, continue, pass

number=4
number= number+5 if number<5 else number-5
print(number)