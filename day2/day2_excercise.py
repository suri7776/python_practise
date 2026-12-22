# Day 2: 30 Days of python programming

# ===================== Exercises: Level 1 =====================

# Q1. Inside 30DaysOfPython create a folder called day_2. Inside this folder create a file named variables.py
# (done by creating this file)

# Q2. Write a python comment saying 'Day 2: 30 Days of python programming'
#Day 2: 30 Days of python programming

# Q3. Declare a first name variable and assign a value to it
first_name= 'Suryansh'

# Q4. Declare a last name variable and assign a value to it
last_name='jain'

# Q5. Declare a full name variable and assign a value to it
full_name= first_name+' ' +last_name

# Q6. Declare a country variable and assign a value to it
country='india'

# Q7. Declare a city variable and assign a value to it
city='indore'

# Q8. Declare an age variable and assign a value to it
age=25

# Q9. Declare a year variable and assign a value to it
year=2016

# Q10. Declare a variable is_married and assign a value to it
is_married = False

# Q11. Declare a variable is_true and assign a value to it
is_true= True

# Q12. Declare a variable is_light_on and assign a value to it
is_light= False

# Q13. Declare multiple variable on one line
name,Age,phone_no= "suryansh",22,'999999999'

# ===================== Exercises: Level 2 =====================

# Q1. Check the data type of all your variables using type() built-in function
print(type(first_name))
print(type(last_name))
print(type(country))
print(type(city))
print(type(age))
print(type(is_married))
print(type(is_true))
print(type(is_light))
print(type(name))
print(type(Age))
print(type(phone_no))
# Q2. Using the len() built-in function, find the length of your first name
print(len(first_name))

# Q3. Compare the length of your first name and your last name
a=len(first_name)
b=len(last_name)
if a>b:
  print("a is greater than b")
else:
  print("a is less than b")
  

# Q4. Declare 5 as num_one and 4 as num_two
num_one = 5
num_two = 4

# Q5. Add num_one and num_two and assign the value to a variable total
total = num_one + num_two
print("total ",total)

# Q6. Subtract num_two from num_one and assign the value to a variable diff
diff= num_two - num_one
print(diff)

# Q7. Multiply num_two and num_one and assign the value to a variable product
product = num_one*num_two
print(product)

# Q8. Divide num_one by num_two and assign the value to a variable division
division= num_one/num_two
print(division)

# Q9. Use modulus division to find num_two divided by num_one and assign the value to a variable remainder
reminder= num_two%num_one
print(reminder)

# Q10. Calculate num_one to the power of num_two and assign the value to a variable exp
exp= num_one**num_two
print(exp)

# Q11. Find floor division of num_one by num_two and assign the value to a variable floor_division
floor_division= num_one//num_two
print(floor_division)


# Q12. The radius of a circle is 30 meters.
#      Calculate the area of a circle and assign the value to a variable name of area_of_circle
area_of_circle= 3.14*30*30
print(area_of_circle)

# Q13. Calculate the circumference of a circle and assign the value to a variable name of circum_of_circle
r=30
circum_of_circle = 2*3.14*r
print('circumference of circle is:', circum_of_circle)

# Q14. Take radius as user input and calculate the area.
R= int(input("the radius of the circle is " ))
print(R)
area= 3.14*R*R
print("THE AREA OF THE CIRCLE IS: ",area)

import math                      #************************************************************
r=float(input("the radius is: "))
print(r)
area = math.pi*r*r
print('the area of circle is: ', area)
# Q15. Use the built-in input function to get first name, last name, country and age from a user
#      and store the value to their corresponding variable names
first_name= input('first name')
last_name= input('last_name')
Country = input('Country')
age= int(input('age'))
print(first_name,' ',last_name,' ',Country, ' ',age)

# Q16. Run help('keywords') in Python shell or in your file to check for the Python reserved words or keywords
print(help('keywords'))