class Solution:
    def maxArea(self, height: List[int]) -> int:
        i,j=0,len(height)-1
        maxres=0
        while i<j:
            width=j-i
            concap=min(height[i],height[j])
            res=width*concap
            maxres=max(res,maxres)
            if height[i]<height[j]:
                i+=1
            else:
                j-=1
        return maxres

        