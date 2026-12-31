class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        given int array of prices where index is price that day
        can buy on a single day and sell on another 
        return max profit, or 0 if you make no trade

        at least 1 price in the array
        can you buy and sell multiple times?

        approaches:

        greedy:
            going to just find cheapest i can and then do sub
        """

        cheapest, answer = prices[0], 0
        for price in prices:
            cheapest = min(cheapest, price)
            answer = max(answer, price-cheapest)
        return answer

