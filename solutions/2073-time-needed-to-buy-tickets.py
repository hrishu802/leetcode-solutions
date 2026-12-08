class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        n = len(tickets)
        x = tickets[k]
        time = 0
        for i, y in enumerate(tickets):
            buy = x
            if i > k:
            time += min(buy, y)
                buy =x-1

        return time
