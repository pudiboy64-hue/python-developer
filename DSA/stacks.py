
class strack:
    def __init__(self):
        self.stack = []
    def append(self,element):
        self.stack.append(element)
    def pop(self):
        if self.isEmpyt():
            return "the stack is empty"
        return self.stack.pop()  
    def peek(self):
        if self.isEmpyt():
            return "the stack is empty"
        return self.stack.index[-1]
    def isempty(self):
          return len(self.stack)==0
    def leng(self):
        return len(self.stack)
    