#------------DICTIONARY----------
#UNORDERED
#MUTABLE(MODIFIABLE)
# KEY:VALUE PAIR
#NO SLICING AND INDEXING
#different datatypes in one dictionary

#-------------CREATION OF DICTIONARY----------------
empty_dictionary=dict()
print(empty_dictionary)
print(type(empty_dictionary))
dct={}
print(dct)
print(type(dct))
dct= {'key1':'value1','key2':'value2','key3':'value3','key4':'value4'}
person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_marred':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
    }

#------------length of dictionary---------
print(len(dct))
#len() is used for finding the length

#-------------accessing dictionaryitems----------
# we can access dictionary items by referring to its key name
dct= {'key1':'value1','key2':'value2','key3':'value3','key4':'value4'}
print(dct['key1'])   #value1
print(dct['key4'])   #value4

#accessing an item by there key name raises ERROR
#to avoid these error we will have to check if the key exists using 'key' in dct

#get()
#it is used to access item without giving errror if the key dosent exists
print(dct.get('key1'))   #value1
print(dct.get('key5'))    #none

#Q. find the country where he lives

person={'first_name':'Asabeneh','last_name':'Yetayeh','age':250,'country':'Finland','is_marred':True,'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],'address':{'street':'Space street','zipcode':'02210'} }
print(person.get('first_name'),'lives in',person['country'])

#-------------ADDING ITEMS TO THE DICTIONARY----------
#to add new key and value pair into dictionary
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct['key5']= 'value5'
print(dct)


person['job_title']='senior web dev'
person['salary'] = 1000000000
print(person)


#------------MODIFYING A DICTIONARY----------------
dct['key1']='value_one'
print(dct) #{'key1': 'value_one', 'key2': 'value2', 'key3': 'value3', 'key4': 'value4', 'key5': 'value5'}
#this is how we can modify a dictionary
#it is similar to list modifying


#---------- checking keys in dictionary-------
#using 'IN' membership function
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print('key1' in dct)   #true
print('key5' in dct)   #false


#----------removing key and value pair from ditionary---------

#POP(KEY)
#it is used to remove the item with this key

#popintem()
#removes the last item

#del dct['key']
#it removes the item with speecified key name

dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct.pop('key1') #key1 item deleted
dct.popitem()  #last key i.e key4 item deleted
del dct['key2'] # key2 item deleted
print(dct)  #{'key3': 'value3'}


#------------- changing dictionary to list of items------------

#items()
#it changes dictionary to a list of tuples
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print(dct.items())
#dict_items([('key1', 'value1'), ('key2', 'value2'), ('key3', 'value3'), ('key4', 'value4')])\

#---------clearing a ditionary--------
dct.clear()
print(dct) #{}

#-------------deleting a dictionary--------
del dct
#thuis deletes the dictionary

#--------------copying a dictionary=--------
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct_copy=dct.copy()
dct_copy['key6']='value6'
print(dct_copy)
print(dct)
