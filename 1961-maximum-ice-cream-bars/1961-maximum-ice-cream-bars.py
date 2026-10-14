class Solution(object):
    def maxIceCream(self, costs, coins):
        """
        :type costs: List[int]
        :type coins: int
        :rtype: int
        """
        max_cost = max(costs)
        count = [0] * (max_cost + 1)
        for cost in costs:
            count[cost] += 1
        
        bars = 0
        for price in range(1, max_cost + 1):
            if count[price] > 0:
                if coins >= price * count[price]:
                    coins -= price * count[price]
                    bars += count[price]
                else:
                    bars += coins // price
                    break
        return bars