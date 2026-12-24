class Solution:
    def rob(self, nums: List[int]) -> int:
        
        def dp(nums):
            if not nums:
                return 0

            dp = [0, 0]
            for n in nums:
                tmp = max(dp[0] + n, dp[1])
                dp[0] = dp[1]
                dp[1] = tmp
            return dp[1]
        return dp(nums)