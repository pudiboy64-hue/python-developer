# f = open('myfile.txt','r')
# text = f.read()
# print(text)
# f.close()
f = open('myfile3.txt','a')
f.write('hello world')
f.close()
with  open('myfile3.txt','a') as f:

 f.write('hello world')