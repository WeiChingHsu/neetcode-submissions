class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        zero_count = 0
        result = [0] * len(nums)

        for num in nums:
            if num == 0:
                zero_count += 1
                continue
            product *= num
        
        if zero_count > 1:
            return result
        
        for i, num in enumerate(nums):
            if zero_count == 0:
                result[i] = product // num
                continue
            elif zero_count == 1 and num == 0:
                result[i] = product
        
        return result