class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0 #return value 

        left = 0

        for right in range(1,len(prices)):
            
            #buy price is higher than sell price
            if prices[left] >= prices[right]:
                left = right
            
            currProfit = abs(prices[left]-prices[right])
            maxProfit = max(maxProfit,currProfit)

        return maxProfit