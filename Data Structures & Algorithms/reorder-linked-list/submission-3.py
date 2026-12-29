# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        #step 1-find middle element
        slow = head
        fast = head 

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        #now slow is the middle element 
    
        #step 2-reverse other half of the list 

        curr = slow 
        prev = None 

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr 
            curr = temp 
        
        #now the 2nd half of the linked list is reversed, 
        #prev is the head of the reversed linked list

        left = head
        right = prev  

        while right and right.next:

            #L0 -> Ln-1
            temp = left.next
            left.next = right
            left = temp

            #Ln-1 > L1 
            temp = right.next
            right.next = left 
            right = temp




