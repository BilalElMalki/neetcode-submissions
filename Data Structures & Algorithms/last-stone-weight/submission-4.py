import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        while  0 < len(stones):
            if len(stones) > 1: 
                heapq.heapify_max(stones)
                y = heapq.heappop_max(stones)
                x = heapq.heappop_max(stones)

                if x < y:
                    heapq.heappush_max(stones, (y-x))

                if len(stones) == 1:
                    return stones[0]
                elif len(stones) == 0:
                    return 0        
            else:
                return stones[0]

        