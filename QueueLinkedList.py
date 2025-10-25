class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Queue:
    def __init__(self):
        self.front=None
        self.rear=None

    #enQueue operation
    def enQueue(self,data):
        n=Node(data)
        if self.front==None:
            self.front=self.rear=n
        else:
            self.rear.next=n
            self.rear=n

    # deQueue operation
    def deQueue(self):
        if self.front == None:
            print("Empty Queue")
        else:
            temp=self.front
            self.front=self.front.next
            del temp

    # Display operation
    def display(self):
        if self.front == None:
            print("Empty Queue")
        else:
            temp=self.front
            while temp!=None:
                print(temp.data,"=>",end=" ")
                temp=temp.next
            print("NULL")

q=Queue()
q.enQueue(10)
q.enQueue(20)
q.enQueue(30)
q.enQueue(40)
q.enQueue(50)
q.display()
q.deQueue()
q.display()