class Queue:
    def __init__(self):
        self.lis=[]
        self.front=-1
        self.rear=-1
    def enQueue(self,ele):
        self.lis.append(ele)
        self.rear+=1
    def deQueue(self):
        if self.front==self.rear:
            print("Queue is EMPTY !! ")
        else:
            self.front+=1
            return self.lis.pop(0) # As it is a list not array,always 1st element index is 0
    def display(self):
        if self.front==self.rear:
            print("Queue is EMPTY !! ")
        else:
            for i in self.lis:
                print(i,end=" ")
q=Queue()   #obj creation
q.enQueue(10)
q.enQueue(11)
q.enQueue(12)
q.enQueue(13)
q.enQueue(14)
q.enQueue(15)
print("poped : ",q.deQueue())
print("poped : ",q.deQueue())
# print("poped : ",q.deQueue())
print("Queue is :")
q.display()