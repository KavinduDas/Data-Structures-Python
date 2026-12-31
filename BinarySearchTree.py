class Node:
    def __init__(self,key):
        self.key = key
        self.left = None
        self.right = None

def Search(self,key):
    if (self.key is None ):
        return False
    if self.key == key :
        return True
    if ( self.key < key):
        return Search(self.right , key)
    return  Search(self.left , key)
        