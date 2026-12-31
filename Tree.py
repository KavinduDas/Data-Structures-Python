class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

def inorder_traversal(node):
        if node:
            inorder_traversal(node.left)
            print(node.data , end= " ")
            inorder_traversal(node.right)

def preorder_traversal(node):
     if node:
          print(node.data , end= " ")
          preorder_traversal(node.left)
          preorder_traversal(node.right)

def postOrder_traversal(node):
    if node:
        postOrder_traversal(node.left)
        postOrder_traversal(node.right)
        print(node.data ,end = " ")

# Height of a Tree 

def height_tree(node):
     if node is None:
          return 0
     else:
          heightLeft = height_tree(node.left)
          heightRight = height_tree(node.right)
          return max(heightLeft , heightRight)+ 1

# Sum of Elements in a tree

def sumOfElements(node):
     if node is None:
          return 0
     else:
          return (node.data + sumOfElements(node.left) + sumOfElements(node.right))


root = Node(10)
root.left = Node(5)
root.right = Node(20)

print(sumOfElements(root))
inorder_traversal(root)
