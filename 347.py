from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = defaultdict(int)
        for num in nums:
            count[num] += 1
        result = sorted(count.items(), key=lambda x: -x[1])[:k]
        
        return [i[0] for i in result]