class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * (n * 2 )
        for i in range(n):
            ans[i], ans[i + n] = nums[i], nums[i]
        return ans

"""
更簡潔的寫法
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        return nums * 2
"""