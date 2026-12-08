class Solution:
    def maxProfit(self, prices: List[int]) -> int:


        # sliding window
        # max
        # get new min when new min

        # cant get better than old mind

        front, back = 0, 0
        profit = 0

        while back < len(prices):
            # if found new min
            if prices[front] > prices[back]:
                front = back
            
            profit = max(profit, prices[back] - prices[front])
            back += 1
        
        return profit
            




        