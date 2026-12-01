class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        # what is the actual algorithm for this?
        # start at i, find max right of i
        # current max profit will be max - prices[i]
        # max(currMax, newMax)
        for i in range(0, len(prices) -1):
            currMax = max(prices[i+1 : len(prices)])
            res = max(res, currMax - prices[i])
        return res