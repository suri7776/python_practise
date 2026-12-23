# Practice: Days 1-3 (variables, data types, input, type conversion, operators)
# Rule: no looking at notes for the first try. Predict outputs before running.

# ===================== Easy =====================

# P1. Create variables for your name, city, age and whether you are a student (True/False).
#     Print one sentence using all four, e.g.:
#     Suryansh lives in Indore, is 22 years old. Student: True
name= input('what is your name? ')
city= input('where do you live? ')
age = int(input("what is your age? "))
is_student= input('are you a student?(true/false)').lower()=='True'
print(" ",name,"lives in ",city,"is",age,"years old. Student:",is_student)



# P2. Without running it, write down what each line prints. Then run and check.
print(17 // 5) #3
print(17 % 5) # 2
print(2 ** 5) #32   
print(17 / 5) # 3.4
print(int(17 / 5)) #3


# P3. Ask the user for a temperature in Celsius (it can be a decimal).
#     Convert it to Fahrenheit (F = C * 9/5 + 32) and print it rounded to 1 decimal place.
#     Enter temperature in Celsius: 36.6
#     36.6 C is 97.9 F
C= float(input('Enter temperature in Celsius: '))
f = round(C*9/5 +32,1)
print("",C,"C is",f,"F")



# ===================== Medium =====================

# P4. Ask the user for a number of minutes (e.g. 135).
#     Print it as hours and minutes using // and %.
#     Enter minutes: 135
#     135 minutes is 2 hours and 15 minutes
minutes = int(input("Enter minutes:"))
hours = minutes//60
minutes_1= minutes%60
print("",minutes,"minutes is",hours,"hours and",minutes_1,"minutes.")



# P5. Ask the user for the price of an item and the quantity bought.
#     Add 18% GST to the total and print the final bill rounded to 2 decimals.
#     Enter price: 249.50
#     Enter quantity: 3
#     Final bill with GST: 883.23
price= float(input('Enter price:'))
quantity=int(input('Enter quantity:'))
total= round(price*quantity*1.18,2)
print('Final bill with GST; ',total)



# P6. Predict True or False for each, then run to check. In a comment, explain any you got wrong.
print(10 == 10.0) #true
print('10' == 10) #false
print(type(10) == type(10.0)) #false
print('Py' in 'Python') # true
print('py' in 'Python') #false
print(5 > 3 and 2 > 4) #false
print(not (5 > 3)) # false


# P7. Ask the user for a number and print True if it is BOTH even AND greater than 50.
#     Use only operators (no if/else).
#     Enter a number: 64   -> True
#     Enter a number: 47   -> False
number = int(input("enter a number"))
print("number is both even an greater than 50",number%2==0 and number>50)


# ===================== Harder =====================

# P8. Ask the user for a 3-digit number (e.g. 472).
#     Using only // and %, extract each digit and print their sum.
#     Enter a 3-digit number: 472
#     Digits: 4 7 2
#     Sum of digits: 13
#     (Hint: 472 % 10 gives the last digit. 472 // 10 removes it.)
number=int(input('Enter a 3-digit number:'))
one_digit = number%10
hundred_digit = number//100
x = number%100 
ten_digit = (x-one_digit)//10
sum= one_digit + hundred_digit+ ten_digit
print('digits:',hundred_digit, ten_digit, one_digit)
print("Sum of digits:", sum)

# P9. Swap the values of two variables a = 5 and b = 9 in ONE line, without using a third variable.
#     Then print both. Expected: a = 9, b = 5
a=5 
b=9
a,b=b,a
print('Expected; a =',a,'b =',b)


# P10. Ask the user for their birth year. Calculate their age in 2026, and print:
#      - their age
#      - whether they are an adult (True/False)
#      - the number of days they have lived (assume 365 days a year)
#      - True if their age is divisible by 5, else False
#      Enter your birth year: 2001
#      Age: 25
#      Adult: True
#      Days lived: 9125
#      Age divisible by 5: True
birthyear= int(input("Enteryour birth year: "))
age = 2026 - birthyear
Days_lived= age*365
print('Age;',age)
print("Adult:",age>=18)
print("Days lived:",  Days_lived)
print("Age divisible by 5:", age%5==0)
