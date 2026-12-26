class Stack:
    def __init__(self,size):
        self.arr = [None]*size
        self.capacity = size
        self.top = -1

    def push(self , val):
        if self.isFull():
            print("Stack Overflow")
            return
        print("Inserting New Element")
        self.top = self.top + 1
        self.arr[self.top] = val

    def pop(self):
        if self.isEmpty():
            print("Stack is underflow")
            exit(-1)
        print("Deleting an element", self.peek())
        val = self.arr[self.top]
        self.top = self.top -1 
        return val

    def peek(self):
        if self.top == -1:
            print("Stack is empty")
            exit(-1)
        return self.arr[self.top]
    
    def size(self):
        if self.top == -1:
            print("Stack is empty")
        print("Length of stack")
        return self.top +1 

    def isEmpty(self):
        return self.size == 0
    
    def isFull(self):
        return self.capacity == self.size()

stack = Stack(3)
stack.push(10)
stack.push(15)
stack.push(20)
stack.push(40)
stack.pop()

print("Top Element of the stack",stack.peek())
print("Size of the stack ", stack.size())