class Solution: 
    def maximumProfit(self, prices): 
        min_price = prices[0] 
        max_profit = 0 
 
        for price in prices: 
            min_price = min(min_price, price) 
            max_profit = max(max_profit, price - min_price) 
 
        return max_profit

obj = Solution()
print(obj.maximumProfit([1,2,3,4,5,6]))