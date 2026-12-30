# Day 6: Tuples - 30 Days of Python

# ===================== Exercises: Level 1 =====================

# Q1. Create an empty tuple
empty_tuple=()
empty_tuple_1=tuple()


# Q2. Create a tuple containing names of your sisters and your brothers (imaginary siblings are fine)
sisters= ('deshna','rani','shanu')
brothers = ('satvik','arham','aryan','divy')

# Q3. Join brothers and sisters tuples and assign it to siblings
siblings= sisters+brothers
print(sisters)

# Q4. How many siblings do you have?
print('the number of siblings that i have are',len(siblings))


# Q5. Modify the siblings tuple and add the name of your father and mother and assign it to family_members
siblings_list=list(siblings)
siblings_list.append('pradeep')
siblings_list.append('meena')
family_members = tuple(siblings_list)
print(family_members)

# ===================== Exercises: Level 2 =====================

# Q1. Unpack siblings and parents from family_members
family_members_list = list(family_members)
*siblings_list,father_list,mother_list = family_members_list
parents= (father_list,mother_list)
siblings=tuple(siblings_list)

print(siblings)
print(parents)

# Q2. Create fruits, vegetables and animal products tuples.
#     Join the three tuples and assign it to a variable called food_stuff_tp.
fruits= ('apple','banana','mango','strawberry')
vegetables= ('brinjal','tomato','potato','mirchi')
animal_products= ('pedigree','mia-k')
food_stuff_tp= fruits+vegetables+animal_products
print(food_stuff_tp)

# Q3. Change the above food_stuff_tp tuple to a food_stuff_lt list
food_stuff_lt=list(food_stuff_tp)
print(food_stuff_lt)



# Q4. Slice out the middle item or items from the food_stuff_tp tuple or food_stuff_lt list.
x=len(food_stuff_lt)
print(x)

if x%2==0:
    print('the middle terms are:',food_stuff_lt[x//2-1],food_stuff_lt[x//2])
else :
    print('the middle term is:',food_stuff_lt[x//2])    

# Q5. Slice out the first three items and the last three items from food_stuff_lt list
print('the first three items are:',food_stuff_lt[0:3])
print('the last three items are:',food_stuff_lt[-3:])


# Q6. Delete the food_stuff_tp tuple completely
del food_stuff_tp
# Q7. Check if an item exists in tuple:
nordic_countries = ('Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden')
print("denmark is a nordic country", 'Denmark' in nordic_countries)
# Q7a. Check if 'Estonia' is a nordic country
print('estonia is a nordic country:','Estonia' in nordic_countries)

# Q7b. Check if 'Iceland' is a nordic country
print('iceland is a nordic country','Iceland' in nordic_countries)