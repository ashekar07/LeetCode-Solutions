class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        winsum=sum(nums[:k])
        winavg=winsum/k
        maxavg=winavg
        for i in range(k,len(nums)):
            winsum=(winsum-nums[i-k]+nums[i])
            newavg=winsum/k
            maxavg=max(maxavg,newavg)
        return maxavg

