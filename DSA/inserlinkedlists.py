class Node:
    def __init__(self,data):
        self.data =data
        self.next =None
def linkedprint(head):
    currentNode=head
    while currentNode:
        print(currentNode.data,end=" -> ")
        currentNode=currentNode.next
    print("null")
def insert(head,newnode,position):
    if position==1:
        newnode.next=head
        return newnode
    currentnode=head
    for _ in range(position-2):
        if currentnode.next is None:
            break
        currentnode=currentnode.next
    newnode.next=currentnode.next
    currentnode.next=newnode
    return head
node1=Node(3)  
node2=Node(5) 
node3=Node(3) 
node4=Node(6) 
node5=Node(25) 
node6=Node(15) 

node1.next=node2
node2.next=node3
node3.next=node4
node4.next=node5
node5.next=node6
print("berfore execution")
linkedprint(node1)
newnode=Node(43)
node1=insert(node1,newnode,4)
linkedprint(node1)