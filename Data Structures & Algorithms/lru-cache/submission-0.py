class Node:
    def __init__(self,key,value):
        self.key=key
        self.value=value
        self.next=None
        self.prev=None
        
class LRUCache:
    
    def __init__(self, capacity: int):
        self.capacity=capacity
        self.cache={}
        self.right=Node(0,0)
        self.left=Node(0,0)
        self.left.next=self.right
        self.right.prev=self.left
        
    def get(self, key: int) -> int:
        if key in self.cache:
            
            self.cache[key].next.prev=self.cache[key].prev
            self.cache[key].prev.next=self.cache[key].next
            self.right.prev.next=self.cache[key]
            self.cache[key].prev=self.right.prev
            self.right.prev=self.cache[key]
            self.cache[key].next=self.right
            return self.cache[key].value
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].value=value
            self.cache[key].next.prev=self.cache[key].prev
            self.cache[key].prev.next=self.cache[key].next
            self.right.prev.next=self.cache[key]
            self.cache[key].prev=self.right.prev
            self.right.prev=self.cache[key]
            self.cache[key].next=self.right
        elif self.capacity>0:
            self.cache[key]=Node(key,value)
            self.right.prev.next=self.cache[key]
            self.cache[key].prev=self.right.prev
            self.right.prev=self.cache[key]
            self.cache[key].next=self.right
            self.capacity-=1
        else:
            self.cache[key]=Node(key,value)
            self.right.prev.next=self.cache[key]
            self.cache[key].prev=self.right.prev
            self.right.prev=self.cache[key]
            self.cache[key].next=self.right
            
            self.left.next.next.prev=self.left
            temp=self.left.next
            self.left.next=self.left.next.next
            del self.cache[temp.key]
            
                