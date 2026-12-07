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

        #find the intersection within the cycle
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        
        slow2 = 0 
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow 

        