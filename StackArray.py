class Stack:
    def __init__(self):
        self.lis=[]
        self.top=-1
    def push(self,ele):
        self.lis.append(ele)
        self.top+=1
    def pop(self):
        if self.top==-1:
            print("Stack is EMPTY.")
        else:
            self.top-=1
            return self.lis.pop()
    def peek(self):
        if self.top==-1:
            print("Stack is EMPTY.")
        else:
            return self.lis[self.top]
    def display(self):
        if self.top==-1:
            print("Stack is EMPTY.")
        else:
            for i in self.lis:
                print(i,end=" ")

s=Stack()   #obj creation
s.push(10)
s.push(11)
s.push(12)
s.push(13)
s.push(14)
print("poped : ",s.pop())
print("Top element : ",s.peek())
print("poped : ",s.pop())
# print("poped : ",s.pop())
print("Top element : ",s.peek())
print("Stack is :")
s.display()