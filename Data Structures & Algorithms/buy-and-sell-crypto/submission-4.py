class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit, min_price = 0, prices[0] 
        for price in prices:
            if price > min_price:
                profit = max(profit, price-min_price)
            else:
                min_price = price
        return profit