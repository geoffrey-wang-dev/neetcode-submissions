class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #binary search on eating speed
        
        #slowest koko can eat 
        left = 1 

        #fastest koko can eat aka the biggest pile
        right = max(piles)

        res = right #return value 

        while left <= right:

            mid = left + (right-left)//2

            currSum = 0#keep track how many hours it takes to finish all the piles at current eating speed 
            for p in piles:
                currSum += math.ceil(p/mid)
            
            #eating speed is valid but see if we can get a better answer
            if currSum <= h:
                res = mid
                right = mid - 1 
            else: #eating speed is too slow
                left = mid + 1 

        
        return res


