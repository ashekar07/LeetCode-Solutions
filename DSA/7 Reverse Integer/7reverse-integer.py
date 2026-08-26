class Solution:
    def reverse(self, x: int) -> int:
        if x<0:
            sign=-1
        else:
            sign=1
        x1=abs(x)
        rev=0
        
        while x1>0:
            d=x1%10
            rev=rev*10+d
            x1=x1//10
        rev*=sign
        if rev<-2**31 or rev>2**31-1:
            return 0
        return rev
        


            
        