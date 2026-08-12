class libary:
    def __init__(self):
        self.nobooks =0
        self.books =[]
    def add_libary(self,book):
        self.books.append(book)
        self.nobooks = len(self.books)
    def info_show(self):
        print(f"the nuber of boook is {self.nobooks} and name are ")
        for book in self.books:
            print(book)   

        
b1 = libary()
b1.add_libary("harry [p]")
b1.add_libary("harry [p]")
b1.add_libary("harry [p]")
b1.add_libary("harry [p]")
b1.info_show()
