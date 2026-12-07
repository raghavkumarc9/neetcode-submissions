class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mini = 1000
        profit = 0
        for i in prices:
            if i < mini:
                mini = i
            current_profit = i - mini
            if current_profit > profit:
                profit = current_profit
        return profit