from linkedList import LinkedList
def search(self,x):
    current = self.head
    while current != None:
        if current.data == x:
            return True
        current = current.next_node
    return False


my_list = LinkedList()
my_list.append(10)
my_list.append(20)
my_list.append(30)

print(search(my_list,20))
