class Solution:
    def maxArea(self, height: list[int]) -> int:
        MA = 0
        l=0
        r=len(height)-1
        ma = -1
        while l<r:
            w  = r-l
            h =min(height[l],height[r])
            area = h*w
            ma = max(area,ma)
            if height[l]<height[r]:
                l+=1
            else:
                  r-=1
            print()      
        return ma