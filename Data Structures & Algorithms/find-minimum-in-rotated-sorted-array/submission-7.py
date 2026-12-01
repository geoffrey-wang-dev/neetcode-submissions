class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        left = 0 
        right = len(nums)-1
        

    
        while left < right:

            mid = left + (right-left)//2

            #case 1 - array is sorted 
            #min is on the right side 

            if nums[mid] > nums[right]: 
                left = mid + 1 
            else:
                right = mid

                
        return nums[left]
            
            
