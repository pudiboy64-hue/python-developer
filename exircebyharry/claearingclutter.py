import os 
# print(list(dir(os)))
files = os.listdir("picture")
i =1
for file in files:
    if file.endswith(".jpg"):
                
     os.rename(f"picture/{file}",f"picture/{i}.png")
     i = i+1
    print(file) 