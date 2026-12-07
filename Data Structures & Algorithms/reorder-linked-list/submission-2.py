# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #step 1 - find the middle node 
        slow = head
        fast = head

        while fast and fast.next:

            slow = slow.next
            fast = fast.next.next

        #slow is now the middle element 

        #step 2- reverse the second half of list

        prev = None 
        curr = slow

        while curr:
            temp = curr.next
            curr.next = prev 
            prev = curr 
            curr = temp 
        
        #second half of list is reversed now 

        #step 3-combine and make the reordered linkedlist 

        #prev is the head of the reversed linked list

        left = head 
        right = prev

        while right and right.next:
            #L0->Ln-1 
            temp = left.next 
            left.next = right 
            left = temp 

            #Ln-1 -> L1
            temp = right.next
            right.next = left
            right = temp 
        
