# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        curr = ListNode()
        dummy = curr 

        carryover = 0 #carryover value if sum is greater than 10 

        #keep iterating until both lists are empty and there is no carryover value

        while l1 or l2 or carryover!=0:
            val1 = l1.val if l1 else 0 
            val2 = l2.val if l2 else 0 

            totalSum = val1 + val2 + carryover
            carryover = totalSum // 10
            val = totalSum % 10 

            curr.next = ListNode(val)
            curr = curr.next 
            
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None 
        
        return dummy.next 



