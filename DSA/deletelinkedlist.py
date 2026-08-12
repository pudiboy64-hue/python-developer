class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def printf(head):
        currentNode =head
        while currentNode:
            print(currentNode.data,end="->")
            currentNode=currentNode.next
        print("null") 
def nodetodel(head,nodetodet):
        if head==nodetodet:
            return head.next
        currentNode=head   
        while currentNode.next and currentNode.next!=nodetodet:
            currentNode=currentNode.next
        if currentNode.next is None:
            return head
        currentNode.next=currentNode.next.next   
        return head
obj1 =Node("4")   
obj2 =Node("8") 
obj3 =Node("16")      
obj4 =Node("12") 
obj5 =Node("15")
obj6 =Node("10") 
obj7 =Node("20") 

obj1.next=obj2
obj2.next=obj3
obj3.next=obj4
obj4.next=obj5
obj5.next=obj6
obj6.next=obj7
print("before deletion ")
printf(obj1)

obj1=nodetodel(obj1,obj5)
print("after deletion ")

printf(obj1)


