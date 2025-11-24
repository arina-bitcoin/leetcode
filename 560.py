class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        count, prefix_sum = 0, 0
        prefix_map = {0: 1}
        for num in nums:
            prefix_sum += num
            t = prefix_sum - k
            if t in prefix_map:
                count += prefix_map[t]
            prefix_map[prefix_sum] = prefix_map.get(prefix_sum, 0) + 1
        
        return count