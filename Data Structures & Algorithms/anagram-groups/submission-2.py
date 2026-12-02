from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        group = {}

        for str1 in strs:
            group.setdefault("".join(sorted(str1)), []).append(str1)

        return list(group.values())