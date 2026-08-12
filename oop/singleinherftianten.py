class animal:
    def __init__(self,breed,name):
        self.name = name
        self.breed = breed
    def sound(self):
        print( "the sound of the animal is  and thier name is ")
class cat(animal):
    def __init__(self,breed,name):
        animal.__init__(self,breed,name )
        self.name = "cat" 
    def sound(self):
        print("moew")
  
c= cat("cat","moew")
c.sound()
a = animal("dog","dog")
a.sound()
