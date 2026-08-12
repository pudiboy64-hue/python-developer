class TreeNode:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
        self.height=1
def get_height(node):
    if not node:
        return 0
    return node.height
def get_balance(node):
    if not node:
        return 0
    return get_height(node.left)-get_height(node.right)   
def rightrotation(y):
    x=y.left
    t2=x.right
    x.right=y
    y.left=t2
    y.height=1+max(get_height(y.left),get_height(y.right))
    x.height=1+max(get_height(x.left),get_height(x.right)) 
    return x
def leftrotation(x):
    y=x.right
    t2=y.left
    y.left=x
    x.right=t2
    x.height=1+max(get_height(x.left),get_height(x.right))    
    y.height=1+max(get_height(y.left),get_height(y.right))
    return y
def insert(node,data):
    if not node:
        return TreeNode(data)
    if data<node.data:
        node.left=insert(node.left,data)
    elif data>node.data:
        node.right=insert(node.right,data)
    node.height= 1+max(get_height(node.left),get_height(node.right))
    balance=get_balance(node)
    if balance >1 and get_balance(node.left)>0:
        return rightrotation(node)
    if balance >1 and get_balance(node.left)<0:
        node.left=leftrotation(node.left)
        return rightrotation(node)
    if balance <-1 and get_balance(node.right)<=0:
        return leftrotation(node)
    if balance <-1 and get_balance(node.right)>0:
        node.right=rightrotation(node.right)
        return leftrotation(node)
    return node
def mini_value(node):
    current=node
    while current.left is not None:
        current=current.left
    return current
def deletion(node,data):
    if not node:
        return None
    if data<node.data:
        node.left=deletion(node.left,data)
    elif data>node.data:
        node.right=deletion(node.right,data)
    else:
        if not node.left:
            temp=node.right
            node=None
            return temp
        elif not node.right:
            temp=node.left
            node=None
            return temp
        temp=mini_value(node.right)
        node.data=temp.data
        node.right=deletion(node.right,temp.data)
    if node is None:
        return node
    node.height= 1+max(get_height(node.left),get_height(node.right))
    balance=get_balance(node)
    if balance >1 and get_balance(node.left)>=0:
            return rightrotation(node)
    if balance >1 and get_balance(node.left)>0:
            node.left=leftrotation(node.left)
            return rightrotation(node)
    if balance <-1 and get_balance(node.right)<=0:
            return leftrotation(node)
    if balance <-1 and get_balance(node.right)>0:
            node.right=rightrotation(node.right)
            return leftrotation(node)
    return node
def inOrderTraversal(node):
    if node is None:
        return 
    inOrderTraversal(node.left)
    print(node.data,end=" ")
    inOrderTraversal(node.right)
# Inserting the letters
root = None
letters = ['C', 'B', 'E', 'A', 'D', 'H', 'G', 'F']
for letter in letters:
  root = insert(root, letter)

inOrderTraversal(root)
print('\nDeleting A')
root = deletion(root,'A')
inOrderTraversal(root)    

                
    