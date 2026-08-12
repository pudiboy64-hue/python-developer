class Node:
    def __init__(self,data):
        self.data =data
        self.next=None
class queue:
    def __init__(self):
        self.front =None
        self.rear =None
        self.length=0
    def enqueue(self,new):
        new_ele=Node(new)
        if self.rear is None:
            self.front=self.rear=new_ele
            self.length +=1
            return
        self.rear.next=new_ele
        self.rear=new_ele
        self.length +=1
    def dequeue(self):
        if self.isEmpty():
            return "quene is empty"
        temp = self.front
        self.front=temp.next
        self.length -=1
        if self.front is None:
            self.rear =None
            return temp.data
    def peek(self):
        if self.isEmpty(): 
            return "queue is empty"
        return self.front.data
    def isEmpty(self):
     return self.length == 0

    def size(self):
     return self.length

    def printqueue(self):
     temp = self.front
     while temp:
      print(temp.data, end=" -> ")
      temp = temp.next
     print()

# Create a queue
myQueue = queue()

myQueue.enqueue('A')
myQueue.enqueue('B')
myQueue.enqueue('C')

print("Queue: ", end="")
myQueue.printqueue()
print("Peek: ", myQueue.peek())
print("Dequeue: ", myQueue.dequeue())
print("Queue after Dequeue: ", end="")
myQueue.printqueue()
print("isEmpty: ", myQueue.isEmpty())
print("Size: ", myQueue.size())