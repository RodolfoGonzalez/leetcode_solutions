class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        l,r = 0,1
        maxdifference = 0
        while r < len(prices):
            if (prices[r] < prices[l]):
                l = r
            elif(prices[r] - prices[l] > maxdifference):
                maxdifference = prices[r] - prices[l]
            r += 1
        return maxdifference
