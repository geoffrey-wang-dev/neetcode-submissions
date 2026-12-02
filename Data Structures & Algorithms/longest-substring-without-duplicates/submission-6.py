class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        longestSub = 0 

        hashset = set()
        for right in range(len(s)):
            
            while s[right] in hashset:
                hashset.remove(s[left])
                left += 1 

            longestSub = max(right-left+1,longestSub)
            hashset.add(s[right])
    
        return longestSub 