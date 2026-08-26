class Solution:
    def isPalindrome(self, s: str) -> bool:
        ns=""
        
        for i in s:
            if i.isalnum():
                ns+=i.lower()
        a=0
        b=len(ns)-1
        while a<b:
            if ns[a]==ns[b]:
                a+=1
                b-=1
            else:
                return False
                
        return True
       