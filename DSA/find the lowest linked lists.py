class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def traveseandprint(head):
    mini_value=head.data
    currentnode=head.next
    while currentnode:
        if currentnode.data < mini_value:
            mini_value = currentnode.data
        currentnode +=currentnode.next    
    return mini_value
node1= Node(3)
node2=Node(4)
node3=Node(5)
node4 =Node(6)
node1.next=node2
node2.next=node3
node3.next=node4

print("berfore execution ",traveseandprint(node1))