#-----------------SETS----------------------
#unordered,unindexed, set of unique items
#indexing cant be done
#slicing cannot be done
#unique items only
#like mathematics, we can find JOINS,INTERSECTION,DIFFERENCE
# SYMMETRIC DIFFERENCE,SUBSET,SUPERSET,DISJOINT SET
#sets {}


#--------creating a set---------
empty_set = set()
st=set() #although set={.....} but we write set() because only curly brackets gives disctionary
st1={'item1','item2','item3','item4'}
st2={}
print(type(empty_set))
print(type(st))
print(type(st1))
print(type(st2))
# here type of st2 is dict because st2={}

#-------getting length-----
#we use len()
print(len(st1))

#------accessing item in a set--------
#for this we use loops that we will learn afterwards

#-------checking an item-------
#for this we use 'IN' membership function
fruits={'mango','banana','pears','apple','melon'}
print('guvava is part of the set fruits:','guvava' in fruits)
# syntax
st = {'item1', 'item2', 'item3', 'item4'}
print("Does set st contain item3? ", 'item3' in st) # Does set st contain item3? True

#---------adding an item to the set------------
#ADD()
#this is used to ad  SINGLE item in the set
# syntax     set.add(item)
#q.add guvava in fruits
fruits={'mango','banana','pears','apple','melon'}
fruits.add('guvava')
print(fruits)  #{'apple', 'mango', 'guvava', 'pears', 'melon', 'banana'}
#here the set is unordered

#UPDATE()
#it is used to add MULTIPLE ITEMS
# UPDATE() takes LIST(),tuple(),set() etc as an arguement
fruits={'mango','banana','pears','apple','melon'}
fruits.update(['guvava','strawbrry','pears','pumpkin']) #a list is added
print(fruits) # only one pears put in final as we keep nly unigue items in this

fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = ('tomato', 'potato', 'cabbage','onion', 'carrot')
fruits.update(vegetables)   #a tuple is added 
print(fruits)
fruits={'mango','banana','pears','apple','melon'}
fruits.update({'muskmelon'}) #a set is added 
print(fruits)

fruits={'mango','banana','pears','apple','melon'}
vegetables=['brinjal','palak','peas']
fruits.update(vegetables)   #a set and a list are added 
print(fruits)


#-------------------removing an item from set----------
#REMOVE()
#This is used to remove an item from the list 
#VVIMP. make sure the item is present in the list by checking.
#if not present, it will give ERROR
fruits={'mango','banana','pears','apple','melon'}
fruits.remove('mango')
print(fruits)

#discard()
#this is used to remove an item as well
#better than remove as it will not raise error when item not present 
fruits={'mango','banana','pears','apple','melon'}
fruits.discard('mango')
fruits.discard('watermelon')   #no ERROR raised
print(fruits)

#pop()
#pop() removes any item from the list
fruits.pop()
print (fruits) #pears popped out
removed_items=fruits.pop()  #melon popped out
print(fruits)
print(removed_items)


#---------------clearing itemin set-----------------------
#clear() used
fruits={'mango','banana','pears','apple','melon'}
fruits.clear()
print(fruits) #set()

#------------deleting a set --------
del fruits

#---------converting list nto set--------
lst=['item1','item2','item3','item1','item4','item5','item3']
st=set(lst)
print(st)  #{'item1', 'item2', 'item4', 'item5', 'item3'}\
#here for the set,the duplicate item of the set are deleted
fruits = ['banana', 'orange', 'mango', 'lemon','orange', 'banana']
fruits = set(fruits) # {'mango', 'lemon', 'banana', 'orange'}
print(fruits)


#--------joining sets----------
#UNION()
#this method returns a new set
# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item5', 'item6', 'item7', 'item8'}
st3=st1.union(st2)
print(st3) #{'item3', 'item8', 'item6', 'item1', 'item2', 'item5', 'item7', 'item4'}

#UPDATE()
#does not give a new set
#it inserts a set in the given set
# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item5', 'item6', 'item7', 'item8'}
st1.update(st2)
print(st1)

# use of this   '|'
st3=st1|st2
print(st3)

fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = {'tomato', 'potato', 'cabbage','onion', 'carrot'}
fruits.update(vegetables)
print(fruits) # {'lemon', 'carrot', 'tomato', 'banana', 'mango', 'orange', 'cabbage', 'potato', 'onion'}


#--------finding intersection items------
#it gives items that are present in both  the sets
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item3', 'item4', 'item7', 'item8'}  #item 3 and item 4

# intersection()
st3 = st1.intersection(st2)
print(st3)

# '&' 
st3=st1 & st2
print(st3)

#--------------checking subset and superset-------
#ISSUBSET() - SUBSET
#ISSUPERSET() - SUPERSET

st1= {'item1','item2','item3','item4'}
st2={'item1','item2'}
print(st1.issuperset(st2))  #true
print(st2.issubset(st2))    #true

whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
whole_numbers.issubset(even_numbers) # False, because it is a super set
whole_numbers.issuperset(even_numbers) # True

python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.issubset(dragon)     # False

#------------checking difference between two sets------------------
#difference()
#it returns difference between teo sets
# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
st2.difference(st1)
print(st2) # set()
st1.difference(st2)
print(st1)  # {'item1','item2'}

# '-'
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
st3 = st2-st1
print(st3)  # set()



#---------symmetric difference between two sets--------
# this means it returns a set that contsins all items from both sets except item that are present in both the sets
#(A\B) ∪ (B\A)
# syntax
#symmetric_difference()
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
# it means (A\B)∪(B\A)
st2.symmetric_difference(st1) # {'item1', 'item4'} : st2 ^ st1

# ' ^ '
str3=st1^st2
print (st3) #set()

str4=st2^st1
print(str4) #item4 item1


#----------joining sets ------

#those sets that dosent have any common items are called DISJOINT SETS
#ISDISJOINT()
# IT is used to check whether sets joins or disjoint
# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
st2.isdisjoint(st1) # False


