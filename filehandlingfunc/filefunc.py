# with open('myfile.txt','r') as f:
#   print(type(f))  
# #   f.write("this is fahad")
#   f.seek(10)
#   print(f.tell())
#   data =f.read(5)
#   print(data)


with open('example.txt','w') as f:
    f.write('hello world')
    f.truncate(5)
with open('example.txt','r') as f:  
    print(f.read())  
