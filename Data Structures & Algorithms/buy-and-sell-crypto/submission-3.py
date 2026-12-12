class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        we need to return maximum profit given the constraints 
        we can track max profit but to do this in linear time 
        we also need to track the lowest price, i coiuld have bought it at
        """
        max_profit = 0
        min_price = prices[0]
        for i in prices:
            current_profit = i - min_price
            if i < min_price:
                min_price = i
            if current_profit > max_profit:
                max_profit = current_profit
            print(max_profit)
        return max_profit