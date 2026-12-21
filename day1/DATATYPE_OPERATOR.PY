a=5 #integer
b=5.55 #float
c= 1+4j #complex
d="hello" #string
e= True #boolean
f=False #BOOLEAN
g=[1,2,3,4] #LIST of same data type
h=[1,2.5,"hello",True] #LIST of different data types, mutable,ordered,allows duplicate,indexing and slicing is allowed
i=(1,2,3,4)#TUPLE of same data type
j=(1,2.5,"hello",True) #TUPLE of different data types, immutable, allows duplicate, ordered, indexing and slicing is allowed
k={1,2,3,4}# SET of same datatype,unordered,mutable,unique, no indexing, no slicing
l={1,2.5,"hello",True} #SET of different data types,
m={'name':"suryansh",'age':12} #DICTIONARY unordered,mutable,allows duplicate, key value pair,no indexing, no slicing

print(type(a),type(b),type(c),type(d),type(e),type(f),type(g),type(h),type(i),type(j),type(k),type(l),type(m))
#CODE GIVEN IN REPPOSITORY
print(3+1)
print(3-1)
print(3*2)
print(3/2)
print(int(3/2))
print(3**2)
print(8%3)
print(9//3)
print(type(10))
print(type(3.14))
print(type(1+4j))
print(type("helo"))
print(type([1,2,4,4,3]))
print(type((1,2,4,3)))
print(type({1,2,3,4,4}))
print(type({'name':'suryansh','age':12}))

name= input("enter your name: ")
print(name)
print(type(name))

family_name= input("enter your family name: ")
print(family_name)
print(type(family_name))