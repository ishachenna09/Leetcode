class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:

        on = [False]*101
        for b in bulbs:
            on[b] = not on[b] 
        return [i for i in range(1,101) if on[i]]    



        # res = set()
        # for i in bulbs:
        #     if i not in res:
        #         res.add(i)
        #     else:
        #         res.remove(i)    
        # return sorted(res)
        