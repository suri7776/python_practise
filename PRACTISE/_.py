cities = "Indore, Pune, Indore, Delhi, Pune, Mumbai, Indore, Bhopal"
#      Print:
cities=cities.split(', ')
print(cities)
#      - how many times Indore appears
print(cities.count('Indore'))
#      - the unique cities, sorted alphabetically

cities_set=set(cities)
cities_list=list(cities_set)
cities_list.sort()
print('unique:',cities_list)
print('Count:',len(cities_list))
print ('First:',cities_list[0])
print('Last:',cities_list[-1])

#      - the number of unique cities
#      - the first and last city alphabetically
#      Indore appears: 3
#      Unique: ['Bhopal', 'Delhi', 'Indore', 'Mumbai', 'Pune']
#      Count: 5
#      First: Bhopal, Last: Pune