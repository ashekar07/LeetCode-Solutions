class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        stk=[]
        n=len(nums)
        ans=[-1]*n
        for i in range(2*n):
            while stk and nums[i%n]>nums[stk[-1]]:
                ele=stk.pop()
                ans[ele]=nums[i%n]
            # if i<n:
            stk.append(i%n)
        return ans
        