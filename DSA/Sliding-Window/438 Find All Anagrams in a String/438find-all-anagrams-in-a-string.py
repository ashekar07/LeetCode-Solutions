class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        k=len(p)
        if k>len(s):
            return []
        pcount=Counter(p)
        window=Counter(s[:k])
        ans=[]
        if pcount==window:
            ans.append(0)
        for i in range(k,len(s)):
            inc=s[i]
            out=s[i-k]
            window[inc]+=1
            window[out]-=1
            if window[out]==0:
                del window[out]
            if pcount==window:
                ans.append(i-k+1)
        return ans