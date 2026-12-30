class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        n = len(nums)
        count = 0

        for i in range(n):
            s = len(str(nums[i]))

            if not s%2:
                count += 1

        return count
