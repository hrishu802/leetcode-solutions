class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        stones.sort()
        while stones:
            a = stones.pop()
            if not stones:
                return a
            
            b = stones.pop()
            if a > b:
                insort_left(stones, a-b)

        return 0
