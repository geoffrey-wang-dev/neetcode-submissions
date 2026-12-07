# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        
        curr = slow = head
        dummy = slow 

        #move the curr nodes based on the value of n 
        
        while n > 0:
            curr = curr.next
            n -= 1 

        #if the node that needs to be removed is the first node 
        if curr == None:
            return dummy.next
        #now curr is at opposite side of the node that needs to be removed 
        #now move slow and curr until curr reaches the end of the linked list

        while curr and curr.next:
            slow = slow.next
            curr = curr.next
         
        slow.next = slow.next.next
        

        return dummy
        