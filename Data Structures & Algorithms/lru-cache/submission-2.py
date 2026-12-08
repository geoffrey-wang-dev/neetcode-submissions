#Doubly Linked List Solution 
class Node:
    def __init__(self,key,val):
        self.key, self.val = key, val
        self.prev = None #point to the node before 
        self.next = None #point to the node after 

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity #max # of key-value pairs cache can hold
        self.cache = {} #hashmap: key -> node

        #dummy nodes for LRU and MRU ends 
        self.left = Node(0,0) #LRU
        self.right = Node(0,0) #MRU
        
        #initially, the doubly linked list is empty, they are pointing to each other 
        self.left.next, self.right.prev = self.right, self.left 

    #Remove a node from linked list(LRU), does not delete the node from dictionary 
    def remove(self,node):
        #Get the nodes before and after the current node that needs to be removed 
        prev,nxt = node.prev,node.next

        #Connect the prev node and next node together, skip the node the node that needs to be removed 
        prev.next, nxt.prev = nxt, prev 

    #Insert a node at the right side(MRU), always insert right before the right dummy node 
    def insert(self,node):
        #get the current last node before the right dummy, and node after new node will be the right dummy 
        prev, nxt = self.right.prev, self.right

        #Make previous node point to new node, make right dummy pointer backward to new node
        prev.next = nxt.prev = node
    
        #make new node point backward to b, and point forward to right dummy 
        node.prev, node.next = prev, nxt
 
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

        
