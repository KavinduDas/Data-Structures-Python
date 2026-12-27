
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class queue:
    def __init__(self):
        self.rear = self.front = None
    
    def isEmpty(self):
        return self.front == None
    
    def Enqueue(self,item):
        temp = Node(item)
        if self.rear == None:
            self.front = self.rear = temp
            return
        self.rear.next = temp
        self.rear = temp
    
    def Dequeue(self):
        if self.isEmpty():
            return 
        temp = self.front
        self.front = temp.next
        if(self.front==None):
            self.rear = None
        return temp.data
    
    def display(self):
        temp = self.front
        while(temp != None):
            print(temp.data, end =" ->")
            temp = temp.next
        print("None")

q = queue()
q.Enqueue(10)
q.Enqueue(20)
q.Enqueue(30)
q.Enqueue(40)

q.Dequeue()

print("Queue Elements: ",q.display())





        