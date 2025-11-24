from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagrams = defaultdict(list)
        for i in strs:
            anagrams[''.join(sorted(i))].append(i)
        result = []
        for k, v in anagrams.items():
            result.append(v)
        return result