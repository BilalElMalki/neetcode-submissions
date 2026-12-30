class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        L = 0
        R = len(nums) - 1
        
        while L < len(nums) - 1:

            if nums[L] == nums[L + 1]:
                nums.pop(L)
            else:
                L += 1

        return len(nums)