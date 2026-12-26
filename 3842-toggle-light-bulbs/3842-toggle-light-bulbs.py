class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = set()
        for i in bulbs:
            if i not in res:
                res.add(i)
            else:
                res.remove(i)    
        return sorted(list(res))
        