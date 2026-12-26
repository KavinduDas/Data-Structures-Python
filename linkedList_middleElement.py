from linkedList import LinkedList

def printMiddle(self):
    slow = self.head
    fast = self.head

    while fast and fast.next_node:
        slow = slow.next_node
        fast = fast.next_node.next_node  
    print("Middle Elemet is,", slow.data)

myList = LinkedList()
myList.append(5)
myList.append(7)
myList.append(9)
myList.append(15)
myList.append(25)

(printMiddle(myList))