class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        mapping = {}
        for i in arr: 
            mapping[i] = mapping.get(i,0)+1
        print(mapping)    
        
        dist = []
        for strs,val in mapping.items():
            if val==1:
                dist.append(strs)
        print(dist)   
        if len(dist) <k:
            return ""
        else:
            return dist[k-1]          

                        