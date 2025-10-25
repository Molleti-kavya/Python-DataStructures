class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

def inOrder(root):
    if root!=None:
        inOrder(root.left)
        print(root.data,end=" ")
        inOrder(root.right)

def preOrder(root):
    if root!=None:
        print(root.data,end=" ")
        preOrder(root.left)
        preOrder(root.right)

def postOrder(root):
    if root!=None:
        postOrder(root.left)
        postOrder(root.right)
        print(root.data, end=" ")

root = Node("A")
root.left = Node("B")
root.right = Node("C")
root.left.left = Node("D")
root.left.right = Node("E")
root.right.left = Node("F")
root.right.right = Node("G")
print("InOrder :", end="  ")
inOrder(root)
print("\nPreOrder :", end="  ")
preOrder(root)
print("\nPostOrder :", end="  ")
postOrder(root)