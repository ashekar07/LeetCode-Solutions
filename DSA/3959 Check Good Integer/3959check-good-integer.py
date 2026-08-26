class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        num=n
        squaresum=0
        res=0
        digit=0
        while num>0:
            dig=num%10
            digit+=dig
            squaresum+=dig*dig
            num//=10
            res=squaresum-digit
        if res>=50:
            return True
        else:
            return False
            