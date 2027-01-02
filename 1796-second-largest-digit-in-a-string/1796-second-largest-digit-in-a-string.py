class Solution:
    def secondHighest(self, s: str) -> int:
        nums = set()
        # first = float('-inf')
        # second = float('-inf')
        for i in s:
            if i.isnumeric():
                nums.add(int(i))
        if len(nums)>1:        
            return (sorted(list(nums))[-2])
        else :
            return -1     
        # return sorted.list(nums)[-1]