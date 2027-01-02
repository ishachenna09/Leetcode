class Solution:
    def secondHighest(self, s: str) -> int:
        # nums = set()
        first = -1
        second = -1
        
        for i in s:
            if i.isdigit():
                num=int(i)
                if num > first :
                    second=first
                    first = num                    
                elif second<num <first:
                    second = num
                else:
                    pass     
        print(second)        
        return -1 if second ==-inf else second            


                # nums.add(int(i))
        # if len(nums)>1:        
        #     return (sorted(list(nums))[-2])
        # else :
        #     return -1     
        # return sorted.list(nums)[-1]