class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        pre=0
        freq={0:-1}
        for i in range(len(nums)):
            pre+=nums[i]
            rem=pre%k
            # freq[rem]=freq.get(rem,0)+1
            if rem in freq:
                bo=i-freq[rem]
                if bo>=2:
                    return True
            else:
                freq[rem]=i
        return False