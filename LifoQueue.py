from queue import LifoQueue

stack = LifoQueue(maxsize = 3)

print(stack.qsize())

print("Adding Elements ")
stack.put(10)
stack.put(20)
stack.put(30)

print("Size of stack ",stack.qsize())

print("Full ", stack.full())

print(stack.get())
print(stack.get())
