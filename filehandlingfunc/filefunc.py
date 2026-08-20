# with open('myfile.txt','r') as f:
#   print(type(f))  
# #   f.write("this is fahad")
#   f.seek(10)
#   print(f.tell())
#   data =f.read(5)
#   print(data)


# with open('example.txt','w') as f:
#     f.write('hello world')
#     f.truncate(5)
# with open('example.txt','r') as f:  
#     print(f.read())  


# import os
# fahs
#create the name list in a file
a=input("what is your name :")
num_of_logs = int(input("How many logs do you want to create? "))
b=""
for i in range(1,num_of_logs + 1):
 b+= f"\n {i} log number are you :{a}"
# f

with open("example2.txt","a") as f:
   
    
     f.write(b)
   
with open("example2.txt","r")as f:
    print(f.read())   