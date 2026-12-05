'''
data=[(1,3),(2,1),(3,2),(4,5),(5,4)]
print(sorted(data))       #sort on the basis of first element of tuple
result=sorted(data,key=lambda x:x[1])  #pass fxn as argument to sort on the basis of second element of tuple
print(result)
'''

'''
data=[1,3,2,5,4]
result=map(lambda x:x**2 , data)  #pass fxn as argument to map to get square of each element in data
print(list(result))  #map returns a map object
#result gives address of map object, so we need to convert it into list to see the result
'''

'''
nums=[3,6,2,8,1,5,4,7]
result=filter(lambda x:x%2==0,nums)  #pass fxn as argument to filter to get even numbers from nums
print(list(result))  #filter returns a filter object
#result gives address of filter object, so we need to convert it into list to see the result
'''

'''
from functools import reduce
nums=[3,6,2,8,1,5,4,7]
result=reduce(lambda x,y:x+y,nums)  #pass fxn as argument to reduce to get sum of all elements in nums
print(result)  #reduce returns a single value   
'''