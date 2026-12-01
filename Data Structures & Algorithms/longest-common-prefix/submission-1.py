class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        n = len(strs)
        result = ""
        if n == 1:
            return strs[0]
        
        min_len = float('inf')
        
        for sstr in strs:
            min_len = min(min_len, len(sstr))

        for i in range(min_len):
            target = strs[0][i]
            for j in range(1,n):
                if strs[j][i] != target:
                    return result
            result += target

        return result