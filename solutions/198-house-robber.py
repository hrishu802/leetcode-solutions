class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        first, second = 0, 0
        for i in range(n):
            first, second = second, max(nums[i] + first, second)

            
        return second
