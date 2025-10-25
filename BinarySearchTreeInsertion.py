class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
class BST:
    def __init__(self):
        self.root=None
    def insert(self,data):
        n=node(data)
        if self.root==None:
            self.root=n
        else:
            parent=child=self.root
            while child!=None:
                if data<child.data:
                    parent=child
                    child=child.left
                else:
                    parent=child
                    child=child.right
            if data<parent.data:
                parent.left=n
            else:
                parent.right=n

    def inOrder(self,root):
        if root != None:
            self.inOrder(root.left)
            print(root.data, end=" ")
            self.inOrder(root.right)

b=BST()
b.insert(10)
b.insert(20)
b.insert(30)
b.insert(40)
b.insert(4)
b.insert(15)
b.insert(22)
b.inOrder(b.root)