class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        group = {}

        for str1 in strs:
            count = [0] * 26
            for c in str1:
                count[ord(c) - ord('a')] += 1

            group.setdefault(tuple(count), []).append(str1)

        return list(group.values())