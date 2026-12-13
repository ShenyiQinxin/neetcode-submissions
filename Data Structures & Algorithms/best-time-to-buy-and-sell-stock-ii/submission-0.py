class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        curr_profit = 0
        for i in range(1, len(prices)):
            if prices[i-1] < prices[i]:
                curr_profit += prices[i]-prices[i-1]
        return curr_profit
        


        