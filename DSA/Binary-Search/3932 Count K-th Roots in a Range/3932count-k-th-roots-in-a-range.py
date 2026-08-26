class Solution:
    def countKthRoots(self, l: int, r: int, k: int) -> int:
        if k==1:
            return r-l+1
        c=0
        x=0
        while x**k<=r:
            val=x**k
            if val>=l:
                c+=1
            x+=1
        return c
        