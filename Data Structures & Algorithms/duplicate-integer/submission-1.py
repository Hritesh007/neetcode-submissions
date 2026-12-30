class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        diff = len(nums) - len(set(nums))
        if diff:
            return True
        else:
            return False
        
