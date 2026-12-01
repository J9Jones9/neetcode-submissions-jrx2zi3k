class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        max_profit = 0 
        l,r = 0,1

        while r < len(prices):
            cur_profit = prices[r] - prices[l]
            if prices[r] < prices[l]:
                l = r
            
            r += 1
            max_profit = max(cur_profit, max_profit)


        return max_profit

               


        
            