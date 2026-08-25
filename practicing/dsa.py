class Node:
    def __init__(self, item, prev=None, next=None):
        self.prev = prev
        self.item = item
        self.next = next
        
class CircularDll:
    def __init__(self,head = None, last = None):
        self.head = head
        self.last = last
        
    def insertAtBeginning(self,value):
        temp = Node(value)
        if self.head == None:
            self.head = temp
            self.last = temp
            temp.next = temp
            temp.prev = temp
        else:
            temp.next = self.head
            self.head.prev = temp
            self.last.next = temp
            temp.prev = self.last
            self.head = temp
            
    def insertAtEnd(self, value):
        temp = Node(value)
        if self.head == None:
            self.head = temp
            self.last = temp
            temp.next = temp
            temp.prev = temp
        else:
            temp.next = self.head
            self.last.next = temp
            temp.prev = self.last
            self.head.prev = temp
            self.last = temp
        
    def insertAtMiddle(self,value, x):
        temp = Node(value)
        t1 = self.head
        if self.head is None:
            print("List is empty")
            return
        while True:
            if t1.item == x:
                temp.next = t1.next
                temp.prev = t1
                t1.next.prev = temp
                t1.next = temp
                break
                
            if t1 == self.last:
                self.last = temp
                break
            else:
                t1 = t1.next
                
            if t1 == self.head:
                break
            
    def delete(self,x):
        t1 = self.head
        if self.head == None:
            print("The list is empty")
        if self.head.item == x:
            if self.head == self.last:
                self.head = None
                self.last = None
                
            else:
                self.last.next = self.head.next
                self.head = self.head.next
                self.head.prev = self.last
            
        while True:
            if t1.item == x:
                t1.next.prev = t1.prev
                t1.prev.next = t1.next
                if t1 == self.last:
                    self.last = t1.prev
                    self.last.next = self.head
                    self.head.prev= self.last
                break
            else:
                t1 = t1.next
            if t1 == self.head:
                break
            
    def printDCLL(self):
        run = self.head
        if self.head is None:
            print("List is empty")
            return
        while True:
            print(run.item, end = " ")
            run = run.next
            if run == self.head:
                break
            
                
                
obj = CircularDll()
# obj.insertAtBeginning(20)
# obj.insertAtBeginning(10)
obj.insertAtEnd(40)
# obj.insertAtEnd(50)
# obj.insertAtEnd(80)
# obj.insertAtEnd(90)
# obj.insertAtEnd(100)
# obj.insertAtMiddle(30,20)
# obj.insertAtMiddle(60,50)
# obj.insertAtMiddle(70,60)
# obj.delete(10)
# obj.delete(20)
# obj.delete(30)
# obj.delete(40)
obj.printDCLL()