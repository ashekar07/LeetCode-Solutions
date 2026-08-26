class Solution:
    def isPalindrome(self, x: int) -> bool:
        rev=0
        ori=x
        if x<0:
            return False
        while(x>0):
            digit=x%10
            rev=rev*10+digit
            x//=10
        if (ori==rev):
            return True
        else:
            return False
        