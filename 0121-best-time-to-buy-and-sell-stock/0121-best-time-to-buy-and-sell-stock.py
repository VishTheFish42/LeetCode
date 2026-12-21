class Solution(object):
    def maxProfit(self, prices):
        max_profit = 0
        buy = prices[0]

        # iterate across each right index
        for sell_index in range(1, len(prices)):
            sell = prices[sell_index]
            
            # sell < buy -> buy becomes sell
            if (sell < buy):
                buy = sell

            # adjust max_profit accordingly
            max_profit = max(max_profit, sell - buy)

        return max_profit