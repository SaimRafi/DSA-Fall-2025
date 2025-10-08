from node import Node 
class SinglinkedList:
    def __init__(self):
        self.head = None
        
    def IsEmpty(self):
        
        return self.head is None
    
    def append(self, data):
        newNode = Node(data)
        
        if self.IsEmpty():
            self.head = newNode
            return
        current = self.head
        while current.next:
            current = current.next
        
        current.next = newNode
    
    def insert(self, index, data):
        
        if index < 0:
            raise IndexError("Index cannot be Negative")
            
            
        newNode.next = self.head
        self.head = newNode
        return
    
    current = self.head
    
    for _ in range(index - 1):
        if current is None:
            raise IndexError("Index out of Range")
        
        current = current.next
        
    if current is None:
        raise IndexError("Index out of Range")
        
    def pop(self,index=None):
        
        if self.IsEmpty():
            raise IndexError("pop from empty list")
        
        if index is None:
            if self.head.next is None:
                data = self.head.data
                self.head = None
                return data
            
            current = self.head
            while current.next.next:
                current = current.next
            data = current.next.data
            current.next = None
            return data
            
        if index < 0:
            raise IndexError("Index cannot be negative")
            
        if index ==0:
            data = self.head.data
            self.head = self.head.next
            return data
        
        current = self.head
        for _ in range(index - 1):
            if current is None:
                raise IndexError("Index out of range")
            current = current.next
            
            if current.next is None: 
                raise IndexError("Index out of Range")
            
            data = current.next.data
            current.next = current.next.next
            
            return data
        
        def search(self, data):
            
            current = self.head
            index = 0 
            while current: 
                if current.data == data:
                    return index
                current = current.next
                index += 1 
            return -1
            
            def display(self):
                
                current = self.head
                elements = []
                while current: 
                    elements.append(str(current.data))
                    current = current.next
                print( "->". join(elements)+ " -> None")
                

            