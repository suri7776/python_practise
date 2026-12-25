#string
#LENGTH FUNCTION
a='suryansh'
print(len(a)) # 8
#this is used to find the length of string

#MULTILINE COMMENT (when we need to print lines in multiple lines)
print('''hello,my name is suryansh.
i am from indore.
i am 22 years old''')

#concatenation

# (+)
first_name='suryansh'
last_name= "jain"
space = ' '
full_name= first_name+space+last_name
print(first_name)
full_name= first_name+" "+ last_name
print(first_name)
print("my first name is "+first_name+" "+"my last name is "+last_name)
# remeber here, we need to add spaces
age=22
print("i am "+str(age)+" "+'years old')
# we need to convert number to string to concatenate while using(+) way

# (,) comma
#no need to add spaces
#no need to convert number to string
print("my first name is",first_name,"My last name is",last_name,"my age is",age,"years old.")

#(/n)
#this is escape sequence which is used to add text in next line
print("hello!\n i am from indore.")

#/t (adds tab of 4 spaces)
print("s_no.\tname\tage")
print("1\tsuryansh\t22")
print('2\nishchay\t20')

#\\ ( this is used to print backslash)
print("this is backslash(\\)")

#\" or\'  (9this is to add "" and '')
print("what is your \"name\"")


#STRING FORMATTING
#old style (%)
#%s strings
# %d for integers
# %f for float
#%.numer of digitsf - float with no of precision
# %.2f float till 2decimal place
first_name='suryansh'
last_name='jain'
age=22
salary= 10000.5434
line="my first name is %s. my last name is %s. my age is %d. my salary is %.2f." %(first_name,last_name,age,salary)
print(line)

#str.format
first_name = 'Asabeneh'
last_name = 'Yetayeh'
language = 'Python'
formated_string = 'I am {} {}. I teach {}'.format(first_name, last_name, language)
print(formated_string)
a = 4
b = 3

print('{} + {} = {}'.format(a, b, a + b))
print('{} - {} = {}'.format(a, b, a - b))
print('{} * {} = {}'.format(a, b, a * b))
print('{} / {} = {:.2f}'.format(a, b, a / b)) # limits it to two digits after decimal
print('{} % {} = {}'.format(a, b, a % b))
print('{} // {} = {}'.format(a, b, a // b))
print('{} ** {} = {}'.format(a, b, a ** b))



# Strings  and numbers
radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of a circle with a radius {} is {:.2f}.'.format(radius, area) # 2 digits after decimal
print(formated_string)

print('the radius is {}. the area is {:.2f}'.format(radius,area))


#STRING INTERPOLATION / F-strins
#it starts with finally
a = 4
b = 3
print(f'{a} + {b} = {a +b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')

print(f"the radius is {radius}. the area is {area}")

#python strings as sequence of characters
language= 'python'
a,b,c,d,e,f = language
print(a) #p
print(b) #y
print(c) #t
print(d) #h

#assessing characters via INDEX

#INDEXING STRTS FROM 0,1,.......... 
#INDEXING CAN ALSO BE LIKE ..........,-2,-1
#['P'(0),'Y'(1),'T'(2),'H'(3),'O'(4),'N'(5)]
language='python'
print('first letter is',language[0])
print('secnd letter is',language[1])
last_letter_index = len(language) -1
print('lst letter is ',language[last_letter_index])
#negative indexing
language='python'
last_letter= language[-1]
print('last_letter is ',last_letter)

#SLICING
#it is used to give a substring from a string
language='python'
print(len(language))
# length is 6 so index 0to 5
first_three_letter= language[0:3] 
print(first_three_letter)# includes index(0) and exclude inde(3)
last_three_letters = language[3:] #includes 3 till the end
print(last_three_letters)
last_three_letters=language[-3:] #using negative indexing
print(last_three_letters) 
#print 'th'
th=language[2:4]
print(th)
#REVERSING A STRING USING SLICING
greeting= 'hello,world'
print(greeting[::-1])

#skipping while slicing
laanguage= 'python'
#to print 'pto' i.e 0,2,4
pto= laanguage[0:6:2]
print(pto)
#to print p,h,n
phn= laanguage[0:4:3]+language[5]
print(phn) 


#STRING METHODS

#Capitalize()
#it is used to capitalise first character of string
language='i love python'
print(language.capitalize()) #I love python

#COUNT()
#counts the total number of occurences of substring
language='thirty days of python'
print(language.count('t')) #3
print(language.count('th'))#2
#it is also used to find between and starting and end point
#i want to find no. of y between index 7 and 14
print(language.count('y',7,14)) #1


#endswith()
#find whether the string ends with a particular substrng or not
print(language.endswith('on'))  #true

#EXPANDTABS()
#it expands all the tab charactwers with univeral 8 spaces or our decided no.of spaces
language_1='thirty\tdays\tof\tpython'
print(language_1.expandtabs())
print(language_1.expandtabs(14))

#FIND()
#finds the first occurence index of any substring from a string
#if you dont have that substring then it gives -1 as output
print(language.find('t')) #0
print(language.find('o'))  #12
print(language.find('q'))


# RFIND()  
#FINds the last occurence index of the substring
print(language.rfind('n')) #20
print(len(language))

#format()
#format string into a nicer output
name= 'suryansh'
age='22'
city='indore'
description= 'i am {}.my age is {}. i live in {}'.format(name,age,city)
print(description)

#index()
#it finds the first occurence index of the substring of a string
# it is same as find() when output is succeful 
#but if substring not present it gives 'VALUEERROR' AND NOT '-1'
#can add starting and ending cell ass well
print(language.index('t'))
#print(language.index('q'))  # value error given

# RINDEX()
#gives the last or highest index of the substring, #
# yo can add starting and ending index too. #
# returns value error if nort find\
print(language.rindex('n',19))

#isalnum()
#checks alphanumeric character
#remember all character should be alphanumeric
#space - nnot alphanumeric
language='thirtydaysofpython'
print(language.isalnum()) #true
language = 'thirtydays2019'
print(language.isalnum()) #true
language='thirty days of python 2019'
print(language.isalnum()) #false

#isalpha()
#check if all strings are alphabet character
language='thirtydaysofpython'
print(language.isalpha()) #true
language= 'thirthydays2019'
print(language.isalpha()) #false

#isdecimal()
#check if characters are decimals
language='thirtydayysofpython'
print(language.isdecimal()) #false
language='123'
print(language.isdecimal()) #true
language='\u00B2'
print(language.isdecimal()) #false

#isdigit()
#check if all characters are numbers or some special unicode characters
challenge='thirty'
print(challenge.isdigit()) #false
challenge= '123'
print(challenge.isdigit())   #true
challenge= '\u00B2'
print(challenge.isdigit()) #true








