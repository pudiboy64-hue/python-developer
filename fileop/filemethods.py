# f = open('newsys.txt', 'r')
# i=0
# while True:
#     i = i + 1
#     line = f.readlines()
#     if not line:
#         break
#     m1 = line.split(",")[0]
#     m2 = line.split(",")[1]
#     m3 = line.split(",")[2]
#     print(f"marks of tje {i}maths are {m1}")
#     print(f"marks of tje {i}english  are {m2}")
#     print(f"marks of tje {i}urdu are {m3}")
#     print(line)
with open('myfiles','w') as f:
 lines = ['line1','line2','line3']
 for line in lines:
    f.write(line+'\n')
