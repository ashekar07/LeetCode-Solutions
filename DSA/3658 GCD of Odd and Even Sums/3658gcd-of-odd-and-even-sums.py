from math import gcd
class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        # return n
        osum=n*n
        esum=n*(n+1)
        return gcd(osum,esum)


        