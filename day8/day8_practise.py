# Day 8: Dictionaries - 30 Days of Python

# Q1. Create an empty dictionary called dog
dog={}
dog=dict()


# Q2. Add name, color, breed, legs, age to the dog dictionary
dog['name'] ='sheero'
dog['color'] = 'white'
dog['breed'] ='labrador'
dog['legs'] = 4
dog['age']=8
print(dog)
# Q3. Create a student dictionary and add first_name, last_name, gender, age, marital status,
#     skills, country, city and address as keys for the dictionary
student = {}
student['first_name'] = 'suryansh'
student['last_name'] = 'jain'
student['gender'] = 'male'
student['age'] = 22
student['marital status'] = 'unmarried'
student['country']='india'
student['skills']=['python','java', 'springboot']
student['city'] = 'indoristan'
student['address']='xyz aa sjdns djn djkkx cdknc ' 
print(student)

# Q4. Get the length of the student dictionary
print('the length of student dictionary is',len(student))

# Q5. Get the value of skills and check the data type, it should be a list
y=student['skills']
print(type(y))
print(y)

# Q6. Modify the skills values by adding one or two skills
y=student.get('skills')
print(y)
y.insert(1,'sql')
y.append('powerbi')
print(y)
student['skills']= y
print(student)

# Q7. Get the dictionary keys as a list
print(list(student.keys()))

# Q8. Get the dictionary values as a list
print(list(student.values()))

# Q9. Change the dictionary to a list of tuples using items() method
print(list(student.items()))

# Q10. Delete one of the items in the dictionary
student.popitem()
student.pop('first_name')
del student['skills']
print(student)

# Q11. Delete one of the dictionaries
del student