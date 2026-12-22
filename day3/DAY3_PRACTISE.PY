# Day 3: Operators - 30 Days of Python

# Q1. Declare your age as integer variable
age = int(input('my age is'))
Age = 22
print(age)
print(Age)


# Q2. Declare your height as a float variable
height= float(input('my height is:'))
print('my height is: ', height) 
Height= 144.4
print("my height is:", Height)

# Q3. Declare a variable that store a complex number
complex_no= 3+4j
print(complex_no)
print(type(complex_no))
Complex_no= complex(input("give a complex numers;"))
print(Complex_no)
# Q4. Write a script that prompts the user to enter base and height of the triangle
#     and calculate an area of this triangle (area = 0.5 x b x h).
#     Expected output:
#         Enter base: 20i
#         Enter height: 10
#         The area of the triangle is 100
b= int(input("Enter base: "))
h= int(input("Enter height: "))
area= int(0.5*b*h) 
print("The area of the triangle is ",area)


# Q5. Write a script that prompts the user to enter side a, side b, and side c of the triangle.
#     Calculate the perimeter of the triangle (perimeter = a + b + c).
#     Expected output:
#         Enter side a: 5
#         Enter side b: 4
#         Enter side c: 3
#         The perimeter of the triangle is 12
a= int(input('Enter side a: '))
b= int(input('Enter side b: '))
c= int (input("Enter side c: "))
perimeter = int(a +b+c)
print("The perimeter of the triangle is ",perimeter)

# Q6. Get length and width of a rectangle using prompt.
#     Calculate its area (area = length x width) and perimeter (perimeter = 2 x (length + width))
length= float(input('length of rectangle is '))
width= float(input("width of rectangle is "))
area = length*width
perimeter = 2*(length+width)
print ("area of rectangle is ",area)
print("perimeter of triangle is ",perimeter)

# Q8. Calculate the slope, x-intercept and y-intercept of y = 2x - 2

m=2
c=-2
slope=m
y_intercept = m*0 + c
x_intercept = -c/m
print("slope",slope)
print("x_intercept ",x_intercept)
print("y_intercept ",y_intercept)



# Q9. Slope is (m = (y2 - y1) / (x2 - x1)).
#     Find the slope and Euclidean distance between point (2, 2) and point (6, 10)
x1,y1 = (2,2)
x2,y2= (6,10)
m1= (y2-y1)/(x2-x1) 
dist=round(((y2-y1)**2+(x2-x1)**2)**0.5,2)
print("slope between point is ",m1)
print("distance between point is ",dist)


# Q10. Compare the slopes in tasks 8 and 9.
print("compare slope1 and slope2", m==m1)
print("compare slope1 and slope2 ",m!=m1)
print('compare slope1 and slop2 ', m<=m1)

# Q11. Calculate the value of y (y = x^2 + 6x + 9).
#      Try to use different x values and figure out at what x value y is going to be 0.


# Q12. Find the length of 'python' and 'dragon' and make a falsy comparison statement.


# Q13. Use and operator to check if 'on' is found in both 'python' and 'dragon'


# Q14. I hope this course is not full of jargon.
#      Use in operator to check if jargon is in the sentence.


# Q15. There is no 'on' in both dragon and python


# Q16. Find the length of the text python and convert the value to float and convert it to string


# Q17. Even numbers are divisible by 2 and the remainder is zero.
#      How do you check if a number is even or not using python?


# Q18. Check if the floor division of 7 by 3 is equal to the int converted value of 2.7.


# Q19. Check if type of '10' is equal to type of 10


# Q20. Check if int('9.8') is equal to 10


# Q21. Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?
#      Expected output:
#          Enter hours: 40
#          Enter rate per hour: 28
#          Your weekly earning is 1120


# Q22. Write a script that prompts the user to enter number of years.
#      Calculate the number of seconds a person can live. Assume a person can live hundred years
#      Expected output:
#          Enter number of years you have lived: 100
#          You have lived for 3153600000 seconds.


# Q23. Write a Python script that displays the following table
#          1 1 1 1 1
#          2 1 2 4 8
#          3 1 3 9 27
#          4 1 4 16 64
#          5 1 5 25 125