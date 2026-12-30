class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_count = nums.count(0)
        if zero_count > 1:
            return [0] * len(nums)
        
        total = 1
        for num in nums:
            if num != 0:
                total *= num
                
        output = []
        for num in nums:
            if zero_count == 1:
                output.append(total if num == 0 else 0)
            else:
                output.append(int(total // num))
        return output