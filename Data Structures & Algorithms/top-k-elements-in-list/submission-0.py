from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        if k > len(nums):
            return None

        counts = Counter(nums)

        topKFrequent = [key for key, _ in counts.most_common(k)]
        
        return topKFrequent

        
        