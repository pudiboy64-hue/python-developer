l = [1,2,3,4,5]
my = map(lambda x:x*x*x,l)
print(list(my))

newmy = filter(lambda x : x>2,l)
list(newmy)
# from functools import reduce

# numbers = [2,4,6,8,10]
# t = reduce(lambda x,y:x+y,numbers)
# print(t)
print(newmy)