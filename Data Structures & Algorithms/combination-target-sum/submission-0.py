class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        
        def dfs(i, remain, path: List[int]):
            if remain == 0:
                result.append(path.copy())
                return

            if remain < 0 or i >= len(nums):
                return
            elif remain > 0:
                path.append(nums[i])
                dfs(i, remain - nums[i], path)

                path.pop()
                dfs(i + 1, remain, path)
            else:
                return

        dfs(0, target, [])
        return result
