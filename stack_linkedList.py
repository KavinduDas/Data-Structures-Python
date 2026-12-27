# Implementation of a stack uisng linked List 

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.head = None
    
    def isEmpty(self):
        if self.head == None:
            return True
        else :
            return False
    
    def push(self,data):
        if self.head == None :
            self.head = Node(data)
        else:
            new_node = Node(data)
            new_node.next = self.head
            self.head = new_node 
    
    def pop(self):
        if self.isEmpty():
            return None
        else:
            popnode = self.head
            self.head = self.head.next
            popnode.next = None
            return popnode.data

    def peek(self):
        if self.isEmpty():
            return None
        else:
            return self.head.data

    def display(self):
        iternode = self.head
       
        if self.isEmpty():
            print("Stack Underflow")
        else:
            items = []
            while (iternode != None):
                items.append(str(iternode.data )) 
                iternode = iternode.next

                if(iternode != None):
                    print(" -> ".join(reversed(items)))
            print()
            return

mystack = Stack()
mystack.push(10)
mystack.push(20)
mystack.push(30)
mystack.push(40)
mystack.push(50)

print("Stack ELements : ")
mystack.display()

mystack.pop()
print("Top element is :")
print(mystack.peek())
