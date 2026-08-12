class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.height = 1

def getHeight(node):
    if not node:
        return 0
    return node.height

def getBalance(node):
    if not node:
        return 0
    # CHANGED: Swapped to right - left
    return getHeight(node.right) - getHeight(node.left)

def rightRotate(y):
    print('Rotate right on node', y.data)
    x = y.left
    T2 = x.right
    x.right = y
    y.left = T2
    y.height = 1 + max(getHeight(y.left), getHeight(y.right))
    x.height = 1 + max(getHeight(x.left), getHeight(x.right))
    return x

def leftRotate(x):
    print('Rotate left on node', x.data)
    y = x.right
    T2 = y.left
    y.left = x
    x.right = T2
    x.height = 1 + max(getHeight(x.left), getHeight(x.right))
    y.height = 1 + max(getHeight(y.left), getHeight(y.right))
    return y

def insert(node, data):
    if not node:
        return TreeNode(data)
    if data < node.data:
        node.left = insert(node.left, data)
    elif data > node.data:
        node.right = insert(node.right, data)

    # Update the height of the ancestor node
    node.height = 1 + max(getHeight(node.left), getHeight(node.right))
    
    # Calculate balance factor using (right - left)
    balance = getBalance(node)

    # CHANGED: All balance factor check signs are now inverted!

    # Right Right Case (Tree is right-heavy, right child is right-heavy or balanced)
    if balance > 1 and getBalance(node.right) >= 0:
        return leftRotate(node)

    # Right Left Case (Tree is right-heavy, right child is left-heavy)
    if balance > 1 and getBalance(node.right) < 0:
        node.right = rightRotate(node.right)
        return leftRotate(node)

    # Left Left Case (Tree is left-heavy, left child is left-heavy or balanced)
    if balance < -1 and getBalance(node.left) <= 0:
        return rightRotate(node)

    # Left Right Case (Tree is left-heavy, left child is right-heavy)
    if balance < -1 and getBalance(node.left) > 0:
        node.left = leftRotate(node.left)
        return rightRotate(node)

    return node

def inOrderTraversal(node):
    if node is None:
        return  # FIXED: Removed the accidental infinite recursion
    inOrderTraversal(node.left)
    print(node.data, end=", ")
    inOrderTraversal(node.right)

# Inserting nodes
root = None
letters = ['C', 'B', 'E', 'A', 'D', 'H', 'G', 'F']
for letter in letters:
    root = insert(root, letter)

print("\nFinal Sorted Tree (In-Order Traversal):")
inOrderTraversal(root)
print()
