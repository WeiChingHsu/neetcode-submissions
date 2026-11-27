class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        n = len(nums)
        if n == 0:
            return False
        # 用空間換時間
        seen = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
        