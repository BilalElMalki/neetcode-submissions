import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        if not piles:
            return 0

        maxNum = max(piles)
        
        if len(piles) == h:
            return maxNum

        left = 1
        right = maxNum
        
        while left < right:
            sumHours = 0
            k = (left + right) // 2
            
            for i in range(len(piles)):
                sumHours += math.ceil((piles[i]/k))

            if sumHours > h:
                left = k + 1
            else:
                right = k

        return left