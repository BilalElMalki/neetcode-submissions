import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify_max(nums)
        result = None
        
        while k > 0:
            result = heapq.heappop_max(nums)
            k-=1

        return result
        