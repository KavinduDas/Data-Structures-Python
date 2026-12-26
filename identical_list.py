from linkedList import LinkedList

def identical(self,listb):
    a = self.head
    b = listb.head

    while(a != None and b!= None):
        if(a.data != b.data):
            return False
        a= a.next_node
        b= b.next_node
    return (a == None and b== None)

list1 = LinkedList()
list1.append(5)
list1.append(10)
list1.append(10)

list2 = LinkedList()
list2.append(5)
list2.append(10)
list2.append(15)

print(identical(list1, list2))