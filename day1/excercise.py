#i have done excercise 1 and 2 in the datatype_operator filed
#Q3.FIND AN EUCLIDIAN DISTANCE BETWEEN (2,3) AND (10,8)
#method 1 
POINT_A=(2,3)
POINT_B=(10,8)
EUCLIDIAN_DISTANCE=(((POINT_B[0]-POINT_A[0])**2 +(POINT_B[1]-POINT_A[1])**2)**0.5)
print("THE EUCLIDIAN DISTANCE BETWEEN A AND B IS ",round(EUCLIDIAN_DISTANCE,2))

#method 2
import math
print(round(math.dist((2,3),(4,3)),2))