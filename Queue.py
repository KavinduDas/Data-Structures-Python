# Implementation of a Queue using  lists

queue = []

queue.append(10)
queue.append(20)
queue.append(30)
queue.append(40)

print("Elements of Queue",queue)

queue.pop(0)
queue.pop(0)
queue.pop(0)
 
print("Elements of Queue after deletion ",queue)

# Implementation using Queue.queue

from queue import Queue

q = Queue(maxsize = 3)
print("Size of queue : ",q.qsize())

q.put(10)
q.put(20)
q.put(30)


print("Size of queue : ",q.qsize())
print("Queue Full/Not :", q.full())

q.get()
q.get()
print("Size of queue : ",q.qsize())
print("Queue Full/Not :", q.full())
