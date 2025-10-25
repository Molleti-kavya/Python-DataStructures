class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class CircularLL:
    def __init__(self):
        self.head =None

    # Insertion operation
    def Insert(self,data):
        n=Node(data)
        if self.head==None:
            self.head=n
            n.next=self.head
        else:
            temp=self.head
            while temp.next!=self.head:
                temp=temp.next
            temp.next=n
            n.next=self.head

    # Deletion operation
    def Deletion(self):
        if self.head==None:
            print("Empty List !")
        else:
            prev=curr=self.head
            while curr.next!=self.head:
                prev=curr
                curr=curr.next
            prev.next=self.head
            del curr
    # Search operation
    def Search(self,data):
        if self.head==None:
            print("Empty List !")
        else:
            temp=self.head
            while temp.next!=self.head:
                if temp.data==data:
                    print("Search Found!")
                    break
                temp=temp.next
            else:
                print("Data not Found")

    #Traverse operation
    def Traverse(self):
        if self.head==None:
            print("Empty List !")
        else:
            temp = self.head
            while temp.next != self.head:
                print(temp.data,"=>",end=" ")
                temp = temp.next
            print(temp.data)

cl=CircularLL()
cl.Insert(10)
cl.Insert(20)
cl.Insert(30)
cl.Insert(40)
cl.Traverse()
cl.Search(50)
cl.Search(30)
cl.Deletion()
cl.Traverse()