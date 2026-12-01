class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        result = []

        # 善用zip來一次處裡多字串的相同位子
        # * + iterable 用來將元素拆開
        # strs = ["flower", "flow", "flight"]
        # zip(*strs) = zip("flower", "flow", "flight") 超猛

        # zip(*strs) => O(n)
        for chars in zip(*strs): # for迴圈最多執行m次，每次產生chars花O(n) , m為最短字串長度
            if len(set(chars)) != 1: # set(chars) => O(n)
                break
            result.append(chars[0]) # O(1)

        # 整個for迴圈 O(m(n + n + 1)) => O(mn)

        return "".join(result) # O(m)

        # total time => O(n + mn + m)
        # 因為n >= 1 => mn >= m
        # total time => O(n + mn)