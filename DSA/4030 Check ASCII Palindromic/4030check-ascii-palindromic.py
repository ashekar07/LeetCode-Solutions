class Solution:
    def isPalindromic(self, s: str) -> bool:
        # if (len(s)==2 and s[0]==s[1]) or len(s)==1:
        #     return True
        # i=0
        # j=len(s)-1
        # while i<j:
        #     if s[i]!=s[j]:
        #         i+=1
        #         j-=1
        #         return False
        # return True
        binary=""
        for ch in s:
            binary+=format(ord(ch),'08b')
        return binary==binary[::-1]
        