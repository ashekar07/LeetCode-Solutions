class Solution:
    def minDistinctFreqPair(self, nums: list[int]) -> list[int]:
        freq={}
        for num in nums:
            if num in freq:
                freq[num]+=1
            else:
                freq[num]=1
        values=list(freq.keys())
        values.sort()
        if len(values)<2:
            return [-1,-1]
        x=values[0]
        for i in range(1,len(values)):
            if freq[values[i]]!=freq[x]:
                return [x,values[i]]
        return [-1,-1]
        