from collections import deque

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if nums == []:
            return 0

        longest = 0
        setNums = set(nums)
        
        for num in setNums:
            if num - 1 not in setNums:
                current_num = num
                current_streak = 1
                
                while current_num + 1 in setNums:
                    current_num += 1
                    current_streak += 1
                    
                longest = max(longest, current_streak)
                
        return longest