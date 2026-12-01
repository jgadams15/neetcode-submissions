class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = prices[0]
        best = 0
        for price in prices[1:]:
            low = min(low, price)
            best = max(best, price - low)
        return best