class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        countSet = set()
        result = False
        for num in nums:
            if num not in countSet:
                countSet.add(num)
            else:
                return True    

        return result   
                
           