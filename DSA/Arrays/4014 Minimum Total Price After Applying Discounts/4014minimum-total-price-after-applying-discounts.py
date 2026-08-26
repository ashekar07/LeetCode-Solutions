class Solution:
    def minPrice(self, prices: list[int], discounts: list[int]) -> float:
        prices.sort(reverse=True)
        discounts.sort(reverse=True)
        j=0
        i=0
        min_cost_ar=0
        while j<len(discounts) and i<len(prices):
            val=((prices[i]*(100-discounts[j]))/100)
            min_cost_ar+=val
            j+=1
            i+=1
        while i<len(prices):
            min_cost_ar+=prices[i]
            i+=1
        # return f"{min_cost_ar:.5f}"
        return min_cost_ar
        