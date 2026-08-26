class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l=0
        winsum=0
        minlen=float('inf')
        for r in range(len(nums)):
            winsum+=nums[r]
            while winsum>=target:
                minlen=min(minlen,r-l+1)
                winsum-=nums[l]
                l+=1
        if minlen==float('inf'):
            return 0
        return minlen