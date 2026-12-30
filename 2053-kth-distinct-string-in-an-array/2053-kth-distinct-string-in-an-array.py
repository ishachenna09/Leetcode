class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        mapping = {}
        for i in arr: 
            mapping[i] = mapping.get(i,0)+1
        print(mapping)    
        
        # dist = []
        for word, count in list(mapping.items()):
            if count !=1:
                del mapping[word]
      
        print(mapping)   
        if len(mapping) <k:
            return ""
        else:
            return  list(mapping)[k-1]        

                        