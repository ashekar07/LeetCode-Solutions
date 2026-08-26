class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        c=0
        used=[False]*len(baskets)
        for i in range(len(fruits)):
            placed=False
            for j in range(len(baskets)):
                if not used[j] and fruits[i]<=baskets[j] :
                    placed=True
                    used[j]=True
                    break
            if not placed:
                c+=1
        return c
        