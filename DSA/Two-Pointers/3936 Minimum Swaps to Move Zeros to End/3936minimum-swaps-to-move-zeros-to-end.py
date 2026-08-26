class Solution:
    def minimumSwaps(self, nums: list[int]) -> int:
        m_steps=0
        i=0
        j=len(nums)-1
        while i<j:
            if nums[i]!=0 and nums[j]==0:
                i+=1
                j-=1
            elif nums[i]==0 and nums[j]!=0:
                nums[i],nums[j]=nums[j],nums[i]
                m_steps+=1
                i+=1
                j-=1
            elif nums[i]!=0 and nums[j]!=0:
                i+=1
            else:
                j-=1
        return m_steps