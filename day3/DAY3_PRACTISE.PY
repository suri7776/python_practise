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
area= float(0.5*b*h) 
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
print("perimeter of rectangle is ",perimeter)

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
x= float(input("the value of x is "))
y=x**2 +6*x+9
print ("the value of y is; ",y)





# Q12. Find the length of 'python' and 'dragon' and make a falsy comparison statement.
a= len('python')
b= len('dragon')
print("length of dragon is not equal to that of python.  ", a!=b)

# Q13. Use and operator to check if 'on' is found in both 'python' and 'dragon'
print( 'on' in 'python' and 'on' in 'dragon')

# Q14. I hope this course is not full of jargon.
#      Use in operator to check if jargon is in the sentence.
print ("is it present: ","jargon" in  "i hope this course is not full of jargon.")

# Q15. There is no 'on' in both dragon and python
print('on' not in 'dragon' and 'on' not in 'python')

# Q16. Find the length of the text python and convert the value to float and convert it to string
y=(len("python"))
print (y)
x= float(y)
print(x)
z=str(x)
print(z)
print(type(z))

# Q17. Even numbers are divisible by 2 and the remainder is zero.
#      How do you check if a number is even or not using python?
a= int(input("the number i: "))
print("a is a even number : ",a%2==0)


               
               

# Q18. Check if the floor division of 7 by 3 is equal to the int converted value of 2.7.
print(7//3 == int(2.7))

# Q19. Check if type of '10' is equal to type of 10
print(type('10')==type(10))


# Q20. Check if int('9.8') is equal to 10
print(int(float('9.8')) == 10)


# Q21. Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?
#      Expected output:
#          Enter hours: 40
#          Enter rate per hour: 28
#          Your weekly earning is 1120
x=int(input("Enter hours: "))
y= int(input("Enter rate per hour: "))
z= x*y
print("Your weekly earning is ",z)


      

# Q22. Write a script that prompts the user to enter number of years.
#      Calculate the number of seconds a person can live. Assume a person can live hundred years
#      Expected output:
#          Enter number of years you have lived: 100
#          You have lived for 3153600000 seconds.
year= int(input("Enter number of years you have lived: "))
seconds= year*365*24*60*60
print("You have lived for ",seconds," seconds.")

# Q23. Write a Python script that displays the following table
#          1 1 1 1 1
#          2 1 2 4 8
#          3 1 3 9 27
#          4 1 4 16 64
#          5 1 5 25 125
n = 1
print(n, n**0, n**1, n**2, n**3)
n = 2
print(n, n**0, n**1, n**2, n**3)
n = 3
print(n, n**0, n**1, n**2, n**3)
n = 4
print(n, n**0, n**1, n**2, n**3)
n = 5
print(n, n**0, n**1, n**2, n**3)

for n in (1,2,3,4,5):
 print(n, n**0, n**1, n**2 ,n**3)
