# Day 5: Lists - 30 Days of Python

# ===================== Exercises: Level 1 =====================

# Q1. Declare an empty list
list_1= []

# Q2. Declare a list with more than 5 items
list_1=['item1','item2','item3','item4','item5','item6','item7']

# Q3. Find the length of your list
print(len(list_1))

# Q4. Get the first item, the middle item and the last item of the list
mid = len(list_1) // 2
print("First:", list_1[0])
print("Middle:", list_1[mid])
print("Last:", list_1[-1])    

# Q4. Get the first item, the middle item and the last item of the list
print(list_1[0])
x= int(len(list_1))
if x%2==0:
    print("middle element is",list_1[x//2])
else:
    print('the middle element is',list_1[(x-1)//2])    

print(list_1[-1])





# Q5. Declare a list called mixed_data_types, put your (name, age, height, marital status, address)
mixed_data_types=['suryansh',22,178.6,'married',{'address':'xyz school,randomnagar','city':"indussss",'pincode': 1234567}]
# Q6. Declare a list variable named it_companies and assign initial values
#     Facebook, Google, Microsoft, Apple, IBM, Oracle and Amazon.
it_companies= ['Facebook','Google','Microsoft','Apple','IBM','Oracle','Amazon']



# Q7. Print the list using print()
print(it_companies)

# Q8. Print the number of companies in the list
print(len(it_companies))

# Q9. Print the first, middle and last company
mid=len(it_companies)//2
print('first company:',it_companies[0])
print('middle company:',it_companies[mid])
print("last company:",it_companies[-1])
# Q10. Print the list after modifying one of the companies
it_companies[2]='zs'
print(it_companies)

# Q11. Add an IT company to it_companies
it_companies.append('osiyatech')
it_companies.insert(0,'meta')
print(it_companies)
# Q12. Insert an IT company in the middle of the companies list
y=len(it_companies)//2
it_companies.insert(y,'Cleartrail')
print(it_companies)

# Q13. Change one of the it_companies names to uppercase (IBM excluded!)
print(it_companies.index('IBM'))
print(it_companies.index('osiyatech'))
it_companies.pop(9)
it_companies.insert(9,'OSIYATECH')
print(it_companies)

#using modyfying of list
x=it_companies.index('meta')
it_companies[x]=it_companies[x].upper()
print(it_companies)

# Q14. Join the it_companies with a string '#;  '
joined_companies='#;  '.join(it_companies)
print(joined_companies)
# Q15. Check if a certain company exists in the it_companies list.
print('infosys is in the list:','infosys' in it_companies)

# Q16. Sort the list using sort() method
it_companies.sort(key=str.lower)
print(it_companies)

# Q17. Reverse the list in descending order using reverse() method
it_companies.reverse()
print(it_companies)

# Q18. Slice out the first 3 companies from the list
print('the first three companies are:',it_companies[0:3])

# Q19. Slice out the last 3 companies from the list
print('the last three companies are:',it_companies[-3:0])

# Q20. Slice out the middle IT company or companies from the list
x=int(len(it_companies))
if  x%2==0:
    print('the middle elments are:',it_companies[(x//2)-1:(x//2)+1])
else:
    print('the middle element is:',it_companies[x//2])    



# Q21. Remove the first IT company from the list
it_companies.pop(0)
print(it_companies)

# Q22. Remove the middle IT company or companies from the list
x= len(it_companies)
if x%2==0:
   del it_companies[x//2 - 1 : x//2 + 1]
   print('the new list is :',it_companies )
else:
   del it_companies[x//2]
   print('the new list is :',it_companies)


# Q23. Remove the last IT company from the list
it_companies.pop()
print(it_companies)
del it_companies[-1]
print(it_companies)
# Q24. Remove all IT companies from the list
it_companies.clear()
print(it_companies)

# Q25. Destroy the IT companies list
del it_companies

# Q26. Join the following lists:
#      front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
#      back_end = ['Node', 'Express', 'MongoDB']
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node', 'Express', 'MongoDB']
full_stack_development=front_end+back_end
print(full_stack_development)

front_end.extend(back_end)
print(front_end)


# Q27. After joining the lists in question 26, copy the joined list and assign it to a variable full_stack,
#      then insert Python and SQL after Redux.
full_stack=full_stack_development.copy()
full_stack.insert(5,'Python')
full_stack.insert(6,'SQL')
print(full_stack)


# ===================== Exercises: Level 2 =====================
# ===================== Exercises: Level 2 =====================

# Q1. The following is a list of 10 students ages:
#     ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
# Q1a. Sort the list and find the min and max age
ages.sort()
min_age=ages[0]
max_age=ages[-1]
print('minimum age is',int(min_age))
print('maximum age is',int(max_age))

# Q1b. Add the min age and the max age again to the list
ages.append(min_age)
ages.append(max_age)
print(ages)
# Q1c. Find the median age (one middle item or two middle items divided by two)
x=len(ages)
if x%2==0:
    print('median age is',(int(ages[x//2-1])+int(ages[x//2]))/2)
else:
    print('the median is',int(ages[x//2]))


# Q1d. Find the average age (sum of all items divided by their number)


average=sum(ages)/len(ages)
print(average)



# Q1e. Find the range of the ages (max minus min)
ages.sort()
print('the range is',ages[-1]-ages[0])

# Q1f. Compare the value of (min - average) and (max - average), use abs() method
ages.sort()

average=sum(ages)/len(ages)
print(average)
min_average=ages[0] - average
max_average=ages[-1]-average
print('min-average is greateror equal to max-average:',abs(min_average)>=abs(max_average))


# Q2. Find the middle country(ies) in the countries list
#     (countries list: data/countries.py in the 30-Days-Of-Python repo)
countries = [
  'Afghanistan',
  'Albania',
  'Algeria',
  'Andorra',
  'Angola',
  'Antigua and Barbuda',
  'Argentina',
  'Armenia',
  'Australia',
  'Austria',
  'Azerbaijan',
  'Bahamas',
  'Bahrain',
  'Bangladesh',
  'Barbados',
  'Belarus',
  'Belgium',
  'Belize',
  'Benin',
  'Bhutan',
  'Bolivia',
  'Bosnia and Herzegovina',
  'Botswana',
  'Brazil',
  'Brunei',
  'Bulgaria',
  'Burkina Faso',
  'Burundi',
  'Cabo Verde',
  'Cambodia',
  'Cameroon',
  'Canada',
  'Central African Republic',
  'Chad',
  'Chile',
  'China',
  'Colombia',
  'Comoros',
  'Congo, Democratic Republic of the',
  'Congo, Republic of the',
  'Costa Rica',
  "Côte d'Ivoire",
  'Croatia',
  'Cuba',
  'Cyprus',
  'Czech Republic',
  'Denmark',
  'Djibouti',
  'Dominica',
  'Dominican Republic',
  'East Timor (Timor-Leste)',
  'Ecuador',
  'Egypt',
  'El Salvador',
  'Equatorial Guinea',
  'Eritrea',
  'Estonia',
  'Eswatini',
  'Ethiopia',
  'Fiji',
  'Finland',
  'France',
  'Gabon',
  'Gambia',
  'Georgia',
  'Germany',
  'Ghana',
  'Greece',
  'Grenada',
  'Guatemala',
  'Guinea',
  'Guinea-Bissau',
  'Guyana',
  'Haiti',
  'Honduras',
  'Hungary',
  'Iceland',
  'India',
  'Indonesia',
  'Iran',
  'Iraq',
  'Ireland',
  'Israel',
  'Italy',
  'Jamaica',
  'Japan',
  'Jordan',
  'Kazakhstan',
  'Kenya',
  'Kiribati',
  'Korea, North',
  'Korea, South',
  'Kuwait',
  'Kyrgyzstan',
  'Laos',
  'Latvia',
  'Lebanon',
  'Lesotho',
  'Liberia',
  'Libya',
  'Liechtenstein',
  'Lithuania',
  'Luxembourg',
  'Madagascar',
  'Malawi',
  'Malaysia',
  'Maldives',
  'Mali',
  'Malta',
  'Marshall Islands',
  'Mauritania',
  'Mauritius',
  'Mexico',
  'Micronesia',
  'Moldova',
  'Monaco',
  'Mongolia',
  'Montenegro',
  'Morocco',
  'Mozambique',
  'Myanmar',
  'Namibia',
  'Nauru',
  'Nepal',
  'Netherlands',
  'New Zealand',
  'Nicaragua',
  'Niger',
  'Nigeria',
  'North Macedonia',
  'Norway',
  'Oman',
  'Pakistan',
  'Palau',
  'Palestine',
  'Panama',
  'Papua New Guinea',
  'Paraguay',
  'Peru',
  'Philippines',
  'Poland',
  'Portugal',
  'Qatar',
  'Romania',
  'Russia',
  'Rwanda',
  'Saint Kitts and Nevis',
  'Saint Lucia',
  'Saint Vincent and the Grenadines',
  'Samoa',
  'San Marino',
  'Sao Tome and Principe',
  'Saudi Arabia',
  'Senegal',
  'Serbia',
  'Seychelles',
  'Sierra Leone',
  'Singapore',
  'Slovakia',
  'Slovenia',
  'Solomon Islands',
  'Somalia',
  'South Africa',
  'South Sudan',
  'Spain',
  'Sri Lanka',
  'Sudan',
  'Suriname',
  'Sweden',
  'Switzerland',
  'Syria',
  'Tajikistan',
  'Tanzania',
  'Thailand',
  'Togo',
  'Tonga',
  'Trinidad and Tobago',
  'Tunisia',
  'Turkey',
  'Turkmenistan',
  'Tuvalu',
  'Uganda',
  'Ukraine',
  'United Arab Emirates',
  'United Kingdom',
  'United States',
  'Uruguay',
  'Uzbekistan',
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe'
]
x=len(countries)
if x%2==0:
    print('the middle countries are',countries[x//2-1],countries[x//2])
else:
    print('the middle countries are',countries[x//2])    


# Q3. Divide the countries list into two equal lists if it is even,
#     if not, one more country for the first half.
x=len(countries)
if x%2==0:
    print('the list of countries are',countries[0:x//2],"and",countries[x//2:])
else:
    print (' the countries are', countries[0:x//2+1],'and',countries[x//2+1:])    

# Q4. ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
#     Unpack the first three countries and the rest as scandic countries.
countries = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
ch,ru,usa,*scandic= countries
print('ch:',ch)
print('ru:',ru)
print('usa:',usa)
print('scandic:',scandic)