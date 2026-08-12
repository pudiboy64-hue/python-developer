def generator():
    for i in range(5):
        yield i

myobj=generator()
# print(next(myobj))   
# print(next(myobj)) 
# print(next(myobj)) 
# print(next(myobj)) 
# print(next(myobj))      
for j in myobj:
    print(j)