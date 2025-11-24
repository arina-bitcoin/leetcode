class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(set(nums)) + 1 <= len(nums)