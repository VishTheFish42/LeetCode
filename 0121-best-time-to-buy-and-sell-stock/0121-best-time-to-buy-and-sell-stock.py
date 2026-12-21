class Solution(object):
    def maxProfit(self, prices):
        max_profit = 0
        cur_profit = 0
        buy = prices[0]

        # iterate across each right index
        for sell_index in range(1, len(prices)):
            sell = prices[sell_index]
            
            # sell < buy -> buy becomes sell
            if (sell < buy):
                buy = sell

            # adjust cur_profit and max_profit accordingly
            cur_profit = max(cur_profit, sell - buy)
            max_profit = max(max_profit, cur_profit)

        return max_profit