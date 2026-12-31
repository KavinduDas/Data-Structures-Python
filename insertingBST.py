class Node:
    def __init__(self , key):
        self.key = key
        self.left = None
        self.right = None

def Insert(node,key):
    if node is None:
        return Node(key)
    
    if key < node.key:
        node.left = Insert(node.left, key)
    elif key > node.key:
        node.right = Insert(node.right , key)
    return node

def inorder(node):
    if node:
        inorder(node.left)
        print(node.key , end= "->")
        inorder(node.right)
         
    


root = None
root = Insert(root,30)
Insert(root,10)
Insert(root,50)
Insert(root,15)

inorder(root)
print()
