class Node:
    def __init__(self , data= None):
        self.data = data
        self.next = None

class LinekdList:
    def __init__(self):
        self.head = None

    def add_node(self , data):
        new_node = Node(data)

        if self.head is None :
            self.head = new_node
        else:
            current = self.head
            while current.next is not None :
                current = current.next
            current.next = new_node

    def  find_Max(self):
        if self.head is None:
            return None
        max_val = self.head.data
        current = self.head.next

        while current is not None:
            if current.data > max_val:
                max_val = current.data  
            current = current.next  
        return max_val
    
    def __str__(self):
        result = ""
        current = self.head
        while current:
            result = result+ f"{current.data} -> "
            current = current.next
        return result +" None"
    
    # def deletion(self):
    #     self.head = None

    def DeleteOneValue(self,x):
        current  = self.head 
        previous  = None 
        while current:
            if current.data == x:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next= current.next
                return True
            previous = current
            current = current.next
        return False


        


my_list = LinekdList()
my_list.add_node(10)
my_list.add_node(20)
my_list.add_node(30)
my_list.add_node(15)

maximum = my_list.find_Max()

print(maximum)
print(my_list)

# my_list.deletion()
my_list.DeleteOneValue(50)
print("After deletion" , my_list)


        
    
