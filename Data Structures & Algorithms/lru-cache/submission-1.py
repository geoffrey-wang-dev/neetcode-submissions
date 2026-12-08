#Doubly Linked List Solution 
class Node:
    def __init__(self,key,val):
        self.key = key #key of entry
        self.val = val #value of entry 
        self.prev = None #point to the node before 
        self.next = None #point to the node after 

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity #max # of key-value pairs cache can hold
        self.cache = {} #hashmap: key -> node

        #dummy nodes for LRU and MRU ends 
        self.left = Node(0,0) #LRU
        self.right = Node(0,0) #MRU
        
        #initially, the doubly linked list is empty
        self.left.next = self.right
        self.right.prev = self.left 

    #Remove a node from linked list(LRU), does not delete the node from dictionary 
    def remove(self,node):
        #Get the nodes before and after the current node that needs to be removed 
        prev = node.prev
        nxt = node.next

        #connect the prev node and next code together skipping the node the node that needs to be removed 
        prev.next = nxt
        nxt.prev = prev 

    #Insert a node at the right side(MRU), always insert right before the right dummy node 
    def insert(self,node):
        #get the current last node before the right dummy
        prev = self.right.prev
        #node after our new node will be the right dummy 
        nxt = self.right

        #connect the previous node to our new node
        prev.next = node 
    
        #make new node point backward to b 
        node.prev = prev
        #make new node point forward to right dummy
        node.next = nxt
        #make right point backward to our next node
        nxt.prev = node 
        #new inserted node is now the MRU 

    #Retrieve a value from the cahce 
    def get(self, key: int) -> int:
        #if the key doesn't exist, return -1 
        if key in self.cache :
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        else:
            return -1 

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key,value)
        self.insert(self.cache[key])

        if len(self.cache) > self.capacity:
            LRU = self.left.next
            self.remove(LRU)
            del self.cache[LRU.key]

        
