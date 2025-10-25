class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
class LList:
    def __init__(self):
        self.head = None

    # Insert operation
    def insertAtFirst(self,data):
        n=Node(data)
        if self.head==None:
            self.head=n
        else:
            n.next=self.head
            self.head=n

    def insertAtLast(self, data):
        n=Node(data)
        if self.head==None:
            self.head=n
        else:
            temp=self.head
            while temp.next!=None:
                temp=temp.next
            temp.next=n
    def insertAtPosition(self, data,pos):
        n=Node(data)
        if self.head==None:
            self.head=n
        else:
            # temp=self.head
            # for i in range(1,pos):
            #     temp = temp.next
            # n.next=temp.next
            # temp.next=n
            curr=prev=self.head
            for i in range(pos):
                prev=curr
                curr=curr.next
            prev.next=n
            n.next=curr

    # Delete operation
    def deleteAtFirst(self):
        if self.head == None:
            print("EMPTY LIST. DELETION IS NOT POSSIBLE !")
        temp=self.head
        self.head=self.head.next
        del temp

    def deleteAtLast(self):
        if self.head == None:
            print("EMPTY LIST. DELETION IS NOT POSSIBLE !")
        else:
            prev=curr= self.head
            while curr.next != None:
                prev = curr
                curr = curr.next
            del curr
            prev.next=None
    def deleteAtPosition(self,pos):
        if self.head == None:
            print("EMPTY LIST. DELETION IS NOT POSSIBLE !")
        else:
            prev = curr = self.head
            for i in range(pos):
                prev = curr
                curr = curr.next
            prev.next=curr.next
            del curr

    # search operation
    def search(self,data):
        temp=self.head
        while temp!=None:
            if temp.data==data:
                print("Data Found")
                break
            temp=temp.next
        else:
            print("Data not Found.")

    # Traverse operation
    def traverse(self):
        if self.head == None:
            print("EMPTY LIST !")
        else:
            temp = self.head
            while temp != None:
            # for i in range(11):
                print(temp.data,"=>",end=" ")
                temp=temp.next
            print("Null")


l=LList()
l.insertAtFirst(10)
l.insertAtFirst(20)
l.insertAtFirst(30)
l.insertAtFirst(40)
l.insertAtPosition(60,1)
l.traverse()
l.search(50)
l.search(60)