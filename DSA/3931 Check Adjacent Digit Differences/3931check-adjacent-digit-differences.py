class Solution:
    def isAdjacentDiffAtMostTwo(self, s: str) -> bool:
        
        i=0
        j=1
        while j<len(s):
            if abs(int(s[i])-int(s[j]))>2:
                return False
            i+=1
            j+=1
        return True
                