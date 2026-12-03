class Solution(object):
    def maxProfit(self, prices):
        minprice=prices[0]
        profit=0
        for i in range(1,len(prices)):
            minprice=min(prices[i],minprice)
            profit=max(profit,prices[i]-minprice)
        return profit
        