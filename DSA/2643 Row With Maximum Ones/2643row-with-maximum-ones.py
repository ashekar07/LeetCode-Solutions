class Solution:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        index=0
        maxsum=0
        m=len(mat)
        n=len(mat[0])
        for i in range(m):
            cursum=0
            for j in range(n):
                cursum+=mat[i][j]
            if cursum>maxsum:
                maxsum=cursum
                index=i
        return [index,maxsum]
        