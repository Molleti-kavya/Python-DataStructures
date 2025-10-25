class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top=None
    #push operation
    def push(self,data):
        n=Node(data)
        if self.top==None:
            self.top=n
        else:
            n.next=self.top
            self.top=n

    # pop operation
    def pop(self):
        if self.top == None:
            print("Empty Stack")
        else:
            temp=self.top
            self.top=self.top.next
            del temp
            print("Element is deleted")

    # peek operation
    def peek(self):
        if self.top == None:
            print("Empty Stack")
        else:
            return self.top.data

    # display operation
    def display(self):
        if self.top == None:
            print("Empty Stack")
        else:
            temp=self.top
            while temp!=None:
                print(temp.data,"=>",end=" ")
                temp=temp.next
            print("NULL")

s=Stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.display()
print("Top Element is : ",s.peek())
s.pop()
print("Top Element is : ",s.peek())
s.display()