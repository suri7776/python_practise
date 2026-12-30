# Day 7: Sets - 30 Days of Python

# Given data
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

# ===================== Exercises: Level 1 =====================

# Q1. Find the length of the set it_companies
it_companies_length=len(it_companies)
print(it_companies_length)

# Q2. Add 'Twitter' to it_companies
it_companies.add('twitter')
print(it_companies)

# Q3. Insert multiple IT companies at once to the set it_companies
it_companies.update(('amazon','tesla','noa','nanotech'))
print(it_companies)

# Q4. Remove one of the companies from the set it_companies
it_companies.pop()
print(it_companies)
#it_companies.remove('amazon')
print(it_companies)

# Q5. What is the difference between remove and discard
#     (write the answer as a comment, then show it with code)
#if item not present, remove() gives error while discard() dosent show error
#it_companies.discard('osiyatech')

#it_companies.remove('osiyatech')   KeyError: 'amazon'

# ===================== Exercises: Level 2 =====================

# Q1. Join A and B
C=A.union(B)
print(C)

D= A|B
print(D)

# Q2. Find A intersection B
C= A.intersection(B)
print(C)
D=A&B
print(D)

# Q3. Is A subset of B
print(A.issubset(B))

# Q4. Are A and B disjoint sets
print(A.isdisjoint(B))

# Q5. Join A with B and B with A
C=A.union(B)
D=B.union(A)
print(C)
print(D)


# Q6. What is the symmetric difference between A and B
C=A.symmetric_difference(B)
print(C)



# Q7. Delete the sets completely
del A
del B

# ===================== Exercises: Level 3 =====================

# Q1. Convert the ages to a set and compare the length of the list and the set,
#     which one is bigger?
age = [22, 19, 24, 25, 26, 24, 25, 24]
age_set=set(age)
print('length of list is bigger than set', len(age)>len(age_set))
#true becaue list has duplicat items

# Q2. Explain the difference between the following data types: string, list, tuple and set
#     (write the answer as comments)
# string is a collection of characters. they are stored inside''. theyy can be in list,tuple,set
#list - ordered collection of items. can have different datyatype. slicing and indexing is done.can have duplicates
# tuple - ordered collection of items. can have different datatypes. immutable. slicing and indexing can be dne
#sets-- unordered collection of items. only unique items. no slicing. no indexing. adding, joins, intersection,removing etc cam be done. no slicing , no indexing


# Q3. I am a teacher and I love to inspire and teach people.
#     How many unique words have been used in the sentence?
#     Use the split methods and set to get the unique words.
x = 'I am a teacher and I love to inspire and teach people.'
y=x.split()
print(y)
z=set(y)
print(len(z))