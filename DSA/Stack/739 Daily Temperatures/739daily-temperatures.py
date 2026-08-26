class Solution:
    def dailyTemperatures(self, t: List[int]) -> List[int]:
        #brute force
        # ans=[0]*len(temperatures)
        # for i in range(len(temperatures)):
        #     for j in range(i+1,len(temperatures)):
        #         if temperatures[j]>temperatures[i]:
        #             ans[i]=j-i
        #             break
                
        # return ans
        n=len(t)
        ans=[0]*n
        stk=[]
        for i in range(n):
            while stk and t[i]>t[stk[-1]]:
                idx=stk.pop()
                ans[idx]=i-idx
            stk.append(i)
        return ans

        
