class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n = len(nums)
        all_nums = {i for i in range(1, n + 1)} 
        nums_set = set(nums)
        return list(all_nums - nums_set)