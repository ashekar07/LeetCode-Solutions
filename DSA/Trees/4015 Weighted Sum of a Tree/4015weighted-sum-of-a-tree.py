from collections import defaultdict
class Solution:
    def weightedSum(self, parent: list[int], nums: list[int]) -> int:
        n=len(parent)
        a=defaultdict(list)
        root=-1
        for c,p in enumerate(parent):
            if p==-1:
                root=c
            else:
                a[p].append(c)
        dep=[0]*n
        mh=0
        stk=[(root,1)]
        while stk:
            nd,d=stk.pop()
            dep[nd]=d
            if d>mh:
                mh=d
            for c in a[nd]:
                stk.append((c,d+1))
        ts=0
        for i in range(n):
            weight=nums[i]*(mh-dep[i]+1)
            ts+=weight
        return ts