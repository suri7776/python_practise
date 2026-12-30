#-------------TUPLES-------------
#ORDERED SET OF DIFFERENT DATATYPES
#IMMUTABLE
#NO ADD, INSERT,REMOVE, MODIFY ( TO DO THATCONVERT TUPLE TO LIST)
#SLICING DONE
#INDEXING DONE

#IT IS VERY EASY, NOTHING NEW TO LEARN
#EVERYTHIN IS SIMILAR TO BASIC THINGS WE HAVE LEARNT TILL NOW

empty_tuple=tuple()
empty_tuple_1=()
print(empty_tuple)
print(empty_tuple_1)

#-----------joining of tuples-------
#tpl3 = tpl1 + tpl2


#----------checking items in tuples--------
# 'in' orator is used


#------------tuple to list-----------
tpl=('item1','item2','item3')
tpl_list=list(tpl)
print(tpl_list)    #-------- tuple to list
tpl_tpl=tuple(tpl_list)
print(tpl_tpl) #----------- list to tuple

#--------- deleting a tuple

del tpl
print(tpl)