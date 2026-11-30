class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # The area of water that can be held right of every index 
        # ends when the closest index left of it has a bigger height
        # maxArea will be = min(heights[left], heights[right]) * (right - left)
        # How do we determine which pointer we are incrementing/decrementing?
        # the shorter line is always what limits the area
        maxArea = 0
        currArea = 0
        left, right = 0, len(heights) - 1
        while(left < right):
            currArea = min(heights[left], heights[right]) * (right - left)
            maxArea = max(maxArea, currArea)
            if(heights[left] > heights[right]):
                right -= 1
            else:
                left += 1
        return maxArea
            