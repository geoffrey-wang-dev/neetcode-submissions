class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        """
        #negative marking
        for n in nums:
            #get the original value 
            idx = abs(nums)-1 
        
            #If this index is already negative, we have encountered this number before and it's a duplicate
            if nums[idx] < 0:
                return abs(nums)

            # Mark this number as visited by making it negative
            nums[idx] *= -1 
        
        return -1 
        """

        #fast and slow points(floyd cycle detection)
        slow = 0
        fast = 0

        # Phase 1: Find a meeting point inside the cycle        
        while True:
            slow = nums[slow] #move one step
            fast = nums[nums[fast]] #moves two steps 
            if slow == fast: # eventually meet at the same stop
                break
        
        # Phase 2: Reset slow to the starting position
        # The first meeting point is NOT necessarily the duplicate, It could be anywhere inside the cycle.
        slow2 = 0 


        #Both pointers are now the same number of steps away from the cycle entrance (possibly going around the cycle).
        #This guarantees they will meet at the cycle entrance, which is the duplicate number.
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow 

        