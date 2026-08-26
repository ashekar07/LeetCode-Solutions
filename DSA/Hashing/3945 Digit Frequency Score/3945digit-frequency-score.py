class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        nums=str(n).strip()
        score=0
        for i in nums:
            score+=int(i)
        return score
        