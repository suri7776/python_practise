list()
# ordered, duplicate, stores different datatypes,
# can be modified(mutable)
#slicing and indexing can be done
#contains empty list or duplicates as well

# CREATION OF LIST
#list() is a built in function for creation of list
lst = list()
empty_list= list()
print(len(empty_list)) # 0
# using []
lst=[]
empty_list=[]
print(len(empty_list))

#data representation in list
fruits = ['banana', 'orange', 'mango', 'lemon']                     # list of fruits
vegetables = ['Tomato', 'Potato', 'Cabbage','Onion', 'Carrot']      # list of vegetables
animal_products = ['milk', 'meat', 'butter', 'yoghurt']             # list of animal products
web_techs = ['HTML', 'CSS', 'JS', 'React','Redux', 'Node', 'MongDB'] # list of web technologies
countries = ['Finland', 'Estonia', 'Denmark', 'Sweden', 'Norway'] 
#list of ddifferent datatypes
lst = ['Asabeneh', 250, True, {'country':'Finland', 'city':'Helsinki'}] # list containing different data types

# len() - it is used to find the length of list
print(len(fruits))
print('length of list of vegetables is',len(vegetables))
print('Animal products:',animal_products)
print('Number of animal products:', len(animal_products))
print('Web technologies:', web_techs)
print('Number of web technologies:', len(web_techs))
print('Countries:', countries)
print('Number of countries:', len(countries))

#ACCESSING LIST ITEMS USING POSITIVE INDEXING
fruits = ['banana', 'orange', 'mango', 'lemon']
first_fruit = fruits[0] # we are accessing the first item using its index
print(first_fruit)      # banana
second_fruit = fruits[1]
print(second_fruit)     # orange
last_fruit = fruits[3]
print(last_fruit) # lemon
# Last index
last_index = len(fruits) - 1
last_fruit = fruits[last_index]

#accessing list using negative indexing
fruits = ['banana', 'orange', 'mango', 'lemon']
first_fruit = fruits[-4]
last_fruit = fruits[-1]
second_last = fruits[-2]
print(first_fruit)      # banana
print(last_fruit)       # lemon
print(second_last)      # mango


#UNPACKING LIST ITEMS

lst = ['item1','item2','item3', 'item4', 'item5']
first_item, second_item, third_item, *rest = lst
print(first_item)     # item1
print(second_item)    # item2
print(third_item)     # item3
print(rest)           # ['item4', 'item5']
# Second Example about unpacking list
first, second, third,*rest, tenth = [1,2,3,4,5,6,7,8,9,10]
print(first)          # 1
print(second)         # 2
print(third)          # 3
print(rest)           # [4,5,6,7,8,9]
print(tenth)          # 10
# Third Example about unpacking list
countries = ['Germany', 'France','Belgium','Sweden','Denmark','Finland','Norway','Iceland','Estonia']
gr,fr,bg,*scandic,es=countries
#SLICING FORM LIST

lst = ['item1','item2','item3', 'item4', 'item5']
slice=lst[0:6:2]
print(slice)
fruits = ['banana', 'orange', 'mango', 'lemon']
all_fruits = fruits[0:4] # it returns all the fruits
# this will also give the same result as the one above
all_fruits = fruits[0:] # if we don't set where to stop it takes all the rest
orange_and_mango = fruits[1:3] # it does not include the first index
orange_mango_lemon = fruits[1:]
orange_and_lemon = fruits[::2] # here we used a 3rd argument, step. It will take every 2cnd item - ['banana', 'mango']

#negative indexing
fruits = ['banana', 'orange', 'mango', 'lemon']
all_fruits = fruits[-4:] # it returns all the fruits
orange_and_mango = fruits[-3:-1] # it does not include the last index,['orange', 'mango']
orange_mango_lemon = fruits[-3:] # this will give starting from -3 to the end,['orange', 'mango', 'lemon']
reverse_fruits = fruits[::-1] # a negative step will take the list in reverse order,['lemon', 'mango', 'orange', 'banana']

#modifying list
#list is a mutable datatype
fruits=['banana','mango','orange','lemon','avocado']
fruits[0]='strawberry'
print(fruits)
fruits[-1]='pumpkin'
print(fruits)


#checking items in list
# us of 'in' operator
does_exist= 'strawberry' in fruits
print(does_exist)

#-------------------ADDING ITEMS IN LIST--------------------

# this is done using APPEND()
#its add an item at the end of the existing list
fruits=['apple','banana','strawberry','lime']
append_list =fruits.append('avocado')
print(append_list) # this prints NONE as we need apppend in its new line. here we have changed the list completely. we have made new lit and we dont have the existing list anymore
fruits.append('avocado')
print(fruits)  #['apple', 'banana', 'strawberry', 'lime', 'avocado', 'avocado']


#INSERTING ITEMS INTO LIST
#used to insert single item at a  specified index in the list.
#all the items are shifted by 1 position to the right
#syntax - lst=lst[]
   #      lst.insert(index,item)
fruits=['apple', 'banana', 'strawberry', 'lime', 'avocado', 'avocado']
fruits.insert(2,'guvava')
print(fruits)


#--------------------removing an item------------------------
#REMOVE()
#removes a specified items from a list
#removes the first occurence of that item
fruits=['apple', 'banana', 'guvava', 'strawberry', 'lime', 'avocado', 'avocado']
fruits.remove('avocado') #removes first occuence of 'avocado'
print(fruits)

#POP()
#It is the method used to remove a item from specified index
#removes last item if index not mentioned
fruits=['apple', 'banana', 'guvava', 'strawberry', 'lime', 'avocado']
fruits.pop(1) #removes te item at index 1
print(fruits)
fruits.pop()  #removes the last item
print(fruits)

#DEL
# it is used to remove a specified idex or range of index
#if nothing mntioned in index ,it will return nameerror that fruits not defined 
#so for no index it completely deletes the list
#for the range, first item considered and last item not considered
# if 1:3 item 1,2 deleted not 3
#lst=lst[]
#del lst[starting,:ending]
fruits=['apple', 'guvava', 'strawberry', 'lime']
del fruits[0]  #single item, we can use pop aswell
print(fruits)
del fruits[0:] #range of index deleted
print(fruits)
fruits=['apple', 'guvava', 'strawberry', 'lime']
#del fruits    
#print(fruits)   complete list deleted, nameerror shown (use clear()instead)



#--------clearing list items----------
#clear()
#lst=lst[]
#lst=lst.clear()

fruits=['apple', 'guvava', 'strawberry', 'lime']
fruits.clear()
print(fruits)


#---------copying the list--------------
#copy()
#this is used if we want to make a copy and make sure changes in copy list will not cause any problem to our original list
#lst=lst[]
#lst_copy=lst.copy()
fruits=['apple', 'guvava', 'strawberry', 'lime']
fruits_copy=fruits.copy()
print(fruits_copy)
fruits_copy.pop(0)
print(fruits_copy)  
print(fruits)  #only changes to copy not the original

#----------JOINING LIST----------------

#USING (+) OPERATOR
#list1=list2+list3
negative_number= [-5,-4,-3,-2,-1]
zero= [0]
positive_number= [1,2,3,4,5]
total_number = negative_number+zero+positive_number
print(total_number)  #[-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]


#using EXTEND()
#IT Appends a list to the existing list
# syntax
#list1 = ['item1', 'item2']
#list2 = ['item3', 'item4', 'item5']
#list1.extend(list2) # ['item1', 'item2', 'item3', 'item4', 'item5']
negative_number= [-5,-4,-3,-2,-1]
zero= [0]
positive_number= [1,2,3,4,5]
negative_number.extend(zero)
print(negative_number)  #[-5, -4, -3, -2, -1, 0] zero list appended 
negative_number.extend(positive_number)
print(negative_number)  #[-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]


#------------COUNTING ITEMS IN THE LIST------------
#COUNT()
# return the number of item appears in a list
# syntax
#            lst = ['item1', 'item2']
#            lst.count(item)
fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits.count('orange'))   # 1
ages = [22, 19, 24, 25, 26, 24, 25, 24]
print(ages.count(24))           # 3

#--------- FINDING INDEX IN THE LIST OF AN ITEM-----
# RETURNS index of the item specified
fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits.index('orange'))   # 1
ages = [22, 19, 24, 25, 26, 24, 25, 24]
print(ages.index(24))           # 2, the first occurrence

#----------REVERSING A LIST -----------------
#reverse()
#it is the method that is used to reverse the order of list
'''# syntax
lst = ['item1', 'item2']
lst.reverse()
'''


 
