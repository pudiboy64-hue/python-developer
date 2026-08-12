def greet(fx):
    def show(*args,**kwargs):
        print("welcome our guest")
        fx(*args,**kwargs)
        print("thank for using the lines")
    return show
@greet    
def add(a,b):
    print(a+b)
@greet
def world():
    print("thank for using loi=ges")

add(2,4)
world()