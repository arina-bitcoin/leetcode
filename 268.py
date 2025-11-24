class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        result = 0
        for i, num in enumerate(nums):
            result ^= (i + 1) ^ num
        return result
    

# Еще одно решение, крайне быстрое 

# class Solution:
#     def missingNumber(self, nums: list[int]) -> int:
#         n = len(nums)
#         return n * (n + 1) // 2 - sum(nums)