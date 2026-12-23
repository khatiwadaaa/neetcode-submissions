class Node:
    def __init__(self, value):
        self.value=value
        self.next=None
class MyCircularQueue:
    def __init__(self, k: int):
        self.head=None
        self.rear=None
        self.count=0
        self.k=k

    def enQueue(self, value: int) -> bool:
        if self.isFull()!=True:
            node=Node(value)
            if self.rear!=None:
                self.rear.next=node
                self.rear=node
                self.rear.next=self.head
            else:
                self.head=node
                self.rear=node
            self.count+=1
            return True

        else:
            return False

    def deQueue(self) -> bool:
        if self.count==0:
            return False
        else:
            if self.head!=self.rear:
                self.rear.next=self.head.next
                value=self.head.value
                self.head=self.head.next
                
            else:
                self.head=None
                self.rear=None
            self.count-=1
            return True
            

    def Front(self) -> int:
        if self.head:
            return self.head.value
        else:
            return -1

    def Rear(self) -> int:
        if self.rear:
            return self.rear.value
        else:
            return -1
        

    def isEmpty(self) -> bool:
        if self.count==0:
            return True
        else:
            return False
        

    def isFull(self) -> bool:
        if self.count==self.k:
            return True
        else:
            return False
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()