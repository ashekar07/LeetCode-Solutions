class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k=len(s1)
        freq1={}
        if k>len(s2):
            return False
        for i in s1:
            freq1[i]=freq1.get(i,0)+1
        window={}
        for i in range(k):
            window[s2[i]]=window.get(s2[i],0)+1
        if window==freq1:
            return True
        for i in range(k,len(s2)):
            inc=s2[i]
            out=s2[i-k]
            window[inc]=window.get(inc,0)+1
            window[out]-=1
            if window[out]==0:
                del window[out]
            if window==freq1:
                return True
        return False



        
        