class Solution:
    def maxDigitRange(self, nums: list[int]) -> int:
        def dig_ran(num):
            l=float('-inf')
            s=float('inf')
            while num>0:
                digit=num%10
                l=max(l,digit)
                s=min(s,digit)
                num//=10
            return l-s
        max_ran=0
        for num in nums:
            max_ran=max(max_ran,dig_ran(num))
        ans=0
        for num in nums: 
            if dig_ran(num)==max_ran:
                ans+=num
        return ans
            
        