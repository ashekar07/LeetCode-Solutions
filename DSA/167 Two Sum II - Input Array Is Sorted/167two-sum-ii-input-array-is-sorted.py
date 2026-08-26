class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        s=len(numbers)
        a=0
        b=s-1     
        while(a!=b):
            if numbers[a]+numbers[b]==target:
                return [a+1,b+1]
            elif numbers[a]+numbers[b]>target:
                b=b-1
            else :
                a=a+1
        return [a+1,b+1]
        