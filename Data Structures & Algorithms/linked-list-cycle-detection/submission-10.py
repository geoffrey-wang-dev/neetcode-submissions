# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        slow = head #moves one node at a time
        fast = head #moves two nodes at a time

        #if fast reaches the end there is no cycle 
        while fast and fast.next:
            
            slow = slow.next
            fast = fast.next.next

            if slow == fast: #if slow has the same node that means there is a cycle
                return True 
        

        return False #no cycle 