class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        duparr=[]
        for i in range(len(nums)):
            if nums[i]==0:
                duparr.append(-1)
            else:
                duparr.append(nums[i])
        freq={}
        maxlen=float('-inf')
        freq={0:-1}
        pre=0
        for i in range(len(duparr)):
            pre+=duparr[i]
            if pre in freq:
                maxlen = max(maxlen, i - freq[pre])
            else:
                freq[pre]=i
        if maxlen==float('-inf'):
            return 0
        return maxlen
        