class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxWater = 0
        l, r = 0, len(heights)-1
        while l < r:
            water = (r-l)*min(heights[l],heights[r])
            if water > maxWater:
                maxWater = water
            if heights[r] >= heights[l]:
                l +=1
            elif heights[l] > heights[r]:
                r-=1
        return maxWater
            
