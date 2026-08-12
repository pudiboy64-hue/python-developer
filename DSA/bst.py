class Node:
   def __init__(self,data):
      self.data =data
      self.right=None
      self.left=None
def search(node,target):
    if node is None:
        return None
    elif node.data==target:
        return node
    elif target<node.data:
        return search(node.left,target)
    else:
        return search(node.right,target)
node15=Node(10)
node6=Node(15)
node16=Node(16)
node4=Node(4)
node18=Node(2)
node2=Node(8)
node20=Node(25)

node15.right=node16
node15.left=node2

node2.right=node6
node2.left=node18

node16.right=node20
node16.left=node4





result = search(node15,2)
if result:
  print(f"Found the node with value: {result.data}")
else:
  print("Value not found in the BST.")    