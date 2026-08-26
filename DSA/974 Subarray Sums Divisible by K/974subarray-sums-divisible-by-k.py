class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        pre=0
        c=0
        freq={0:1}
        for num in nums:
            pre+=num
            rem=pre%k
            c+=freq.get(rem,0)
            freq[rem]=freq.get(rem,0)+1
        return c
