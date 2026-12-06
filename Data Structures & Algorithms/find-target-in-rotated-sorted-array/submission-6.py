class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums)-1 


        while left <= right:
            
            mid = left + (right-left)//2

            if nums[mid] == target:
                return mid 
            elif nums[left] <= nums[mid]: #if left side is sorted 
                if nums[left] <= target < nums[mid]: #if target falls between mid and left side, get rid of the 
                    right = mid
                else:
                    left = mid + 1 
            else: #right side is sorted
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1 