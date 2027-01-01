# Practice Set 3: Days 1-8 (strings, lists, tuples, sets, dictionaries)
# Rule: no notes, no searching. Predict before you run.

# P1. Given: product = {'name': 'Laptop', 'price': 55000, 'stock': 12}
#     Apply a 15% discount, reduce stock by 1 (one was sold),
product = {'name': 'Laptop', 'price': 55000, 'stock': 12}
product['price'] = product['price']*0.85
product['stock'] = product['stock']-1
print(product)


#     add a new key 'category' with value 'Electronics', then print:
product['category']='Electronics'
print(product)
#     Laptop (Electronics): Rs 46,750.00 | Stock left: 11
print(product['name'],'('+product['category']+'):','Rs',product['price'],'|','Stock Left:', product['stock'])

# P2. Given: marks = [78, 92, 45, 88, 67, 99, 54]
#     Remove the lowest and highest mark, then print the remaining marks
marks = [78, 92, 45, 88, 67, 99, 54]
marks.sort()
marks.pop(0)
marks.pop(-1)
print('Remaining:',marks)
#     (sorted) and their average rounded to 2 decimals.
print('Average:',round(sum(marks)/len(marks),2))
#     Remaining: [54, 67, 78, 88, 92]
#     Average: 75.8


# P3. Given:  
python_class = {'Asha', 'Ravi', 'Meera', 'John', 'Sara'}
sql_class = {'Ravi', 'Kiran', 'Sara', 'Dev'}
#     Print:
#     - students in BOTH classes

print('student in both classes:',python_class.intersection(sql_class))
#     - students ONLY in the python class
print('student only in python class:',python_class.difference(sql_class))
#     - students in exactly ONE of the classes
print('students in exactly one of the classes:',python_class.symmetric_difference(sql_class))
#     - total number of different students
print('total number of different students:',len(python_class.union(sql_class)))
#     - True/False: is every sql student also a python student?
print('is every sql student also a python student:',sql_class.issubset(python_class))


# P4. Ask the user for a word. Print:
#     - the number of unique letters (ignore capital letters)
#     - those unique letters sorted alphabetically, as a list
#     Enter a word: Mississippi
#     Unique letters: 4
#     ['i', 'm', 'p', 's']
x=input('Enter a word:')
unique_letter=set(x.lower())
print('the number of unique letters;',len(unique_letter))
unique_letter=list(unique_letter)
unique_letter.sort()
print('the sorted list is:',unique_letter)



# P5. Given:
student = {'name': 'Riya', 'marks': {'maths': 85, 'physics': 78, 'chemistry': 91}}
#     - Add 'english': 88 to her marks
student['marks']['English']=88
#     - Change physics to 82
student['marks']['physics'] = 82
#     - Print her total marks and average (2 decimals)
print('total:',sum(student['marks'].values()))
print('average:',round(sum(student['marks'].values())/len(student['marks'].values())))
      #     - Print the list of subjects
print('list of subjects:',student['marks'].values())
list_values=list(student['marks'].keys())
print('Subjects:',list_values)
#     Total: 346
#     Average: 86.5
#     Subjects: ['maths', 'physics', 'chemistry', 'english']



# P6. Predict each output in a comment, then run. Explain any you got wrong.
a = [1, 2, 3]
b = a #[1,2,3]
b.append(4)  #[1,2,3,4]
print(a)  #[1,2,3,4]
c = a.copy()
c.append(5)  #[1,2,3,4,5]
print(a)    #[1,2,3,4]
print([3, 1, 2].sort()) #NONE as it modifies the list
print(sorted([3, 1, 2])) #[1,2,3]
print(len({1, 1, 2, 2, 3})) #3
d = {'x': 1}
print(d.get('y'), d.get('y', 0)) # none 0
print(type({})) #<class 'dict'>
print(type((5,)), type((5))) # <class ' tuple'> <class 'int'>
print({'a': 1, 'a': 2})   #{'a': 2}


# P7.
record = ('Rahul', 24, ('Indore', 'Madhya Pradesh'), ['Python', 'SQL'])
#     Unpack it into name, age, city, state and skills (in ONE line if you can),
age,city,state,skill= record[0],record[1],record[2][0],record[3]
print(age,city,state,skill)
#     add 'Excel' to his skills, then print:
record=record[3].append('Excel')
print(record)
#     Rahul, 24, from Indore (Madhya Pradesh). Skills: Python, SQL, Excel
print(record[0]+', from '+record[2][0]+' ('+record[2][1]+'). Skills: '+record[3][0]+', '+record[3][1]+', '+record[3][2])

# P8. Ask the user for a sentence. Print its words sorted alphabetically]
# P8. Ask the user for a sentence. Print its words sorted alphabetically]
# P8. Ask the user for a sentence. Print its words sorted alphabetically]
x=input('enter a sentence:')
words=x.lower().split('')
words.sort()
print(words)
print('Words:', len(words))
#     (ignore capital letters), joined with ', ', and the number of words.
#     Enter a sentence: Data helps Business make Better choices
#     better, business, choices, data, helps, make
#     Words: 6


# P9. Given:
inventory = {'apples': 50, 'bananas': 30, 'mangoes': 0}
new_stock = {'bananas': 45, 'oranges': 25}
#     - Update inventory with new_stock in one step
inventory.update(new_stock)
print(inventory)
#     - Remove mangoes (out of stock) and print how many were removed
#     - Print True/False: are there more than 40 bananas?
#     - Print the item names as a sorted list
#     Removed mangoes: 0
#     More than 40 bananas: True
#     Items: ['apples', 'bananas', 'oranges']


# P10. Given: cities = "Indore, Pune, Indore, Delhi, Pune, Mumbai, Indore, Bhopal"
#      Print:
#      - how many times Indore appears
#      - the unique cities, sorted alphabetically
#      - the number of unique cities
#      - the first and last city alphabetically
#      Indore appears: 3
#      Unique: ['Bhopal', 'Delhi', 'Indore', 'Mumbai', 'Pune']
#      Count: 5
#      First: Bhopal, Last: Pune