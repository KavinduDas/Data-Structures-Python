class Node:
    def __init__(self, data):
        self.data = data
        self.next_node = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next_node:
            temp = temp.next_node
        temp.next_node = new_node

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, "-> ", end='')
            temp = temp.next_node   # move to the next node
        print("None")

my_list = LinkedList()
my_list.append(5)
my_list.append(10)
my_list.append(15)
my_list.display()