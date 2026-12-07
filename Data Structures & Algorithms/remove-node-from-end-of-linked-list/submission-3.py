# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        
        left = right = head
        dummy = left 

        #move the curr nodes based on the value of n 
        for n in range(n):
            right = right.next

        #edge case: if the node that needs to be removed is the first node 
        if right == None:
            return dummy.next

        #Move both pointers until right reaches None
        while right and right.next:
            left = left.next
            right = right.next
         
        left.next = left.next.next

        return dummy
        