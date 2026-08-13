import multiprocessing
import requests
import os

def func(url,name):
    print(f"strated the download{name}")
    repsone=requests.get(url)
    with open(f"file/picture{name}","wb") as f:
       f.write(repsone.content)
    print(f"ending the download{name}")
if __name__=='__main__':
    if not os.path.exists('file'):
       os.makedirs('file')
url = "https://picsum.photos/2000/3000"
pros=[]
for i in range(5):

 p=multiprocessing.Process(target=func,args=[url,i])
 p.start()
 pros.append(p)
for p in pros:
   p.join()