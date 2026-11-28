class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        l,r = 0, len(heights)-1

        cur_most_water = 0
        
        while l < r:
            
            height = min(heights[l], heights[r])
            width = r - l
            water = height * width
            cur_most_water = max(water, cur_most_water)

            if heights[r] < heights[l]:
                r -= 1
            else:
                l += 1
            
        
        return cur_most_water
