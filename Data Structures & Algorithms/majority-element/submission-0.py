class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        seen = {}
        max_count, max_num = 0, 0
        for num in nums:
            seen[num] = seen.get(num, 0) + 1
            if seen[num] > max_count:
                max_count = seen[num]
                max_num = num
        return max_num