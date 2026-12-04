class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        m=prices[0]
        for i in range(1,len(prices)):
            if prices[i]<m:
                m=prices[i]
            profit=max(profit,(prices[i]-m))
        return profit
