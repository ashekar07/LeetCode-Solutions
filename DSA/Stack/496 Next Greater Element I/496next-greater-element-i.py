class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # ans=[]
       
        # for num in nums1:
        #     idx=nums2.index(num)
        #     max1=-1
        #     for j in range(idx+1,len(nums2)):
        #         if num<nums2[j]:
        #             max1=nums2[j]
        #             break
        #     ans.append(max1)
        # return ans
    
        stk=[]
        maap={}
        ans=[]
        for num in nums2:
            while stk and num > stk[-1]:
                prev=stk.pop()
                maap[prev]=num
            stk.append(num)
        while stk:
            maap[stk.pop()]=-1
        for num in nums1:
            if num in maap:
                ans.append(maap[num])
        return ans


