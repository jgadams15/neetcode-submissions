class Solution:
    def trap(self, height: List[int]) -> int:
        # How do we determine areas where rain water can be trapped?
        # rain water can be trapped between two index's where:
        # no index inbetween has a height greater than either index
        # an edge can never be == 0
        # maybe use read and write poitner, loop through and calculate rainwater 
        # there must be a gap between two index's to hold water
        # trapped in between when right index >= left index
        # add to total
        

        #New approach:
        """
         - Start at first index
         - if height[i+1] < height[i]
         - then water will be filled from height[i] i height[i+1]
         - this will continue until we get to one greater than height[i]
         - lets call height[j]
         - same process.
         - note: we need to consider case where lets say height[j] goes through numbers
            and it reaches the end. 
        - how do we revert water filled with this adjustment? 
        """
        # how do we find the maximum height left and right of an index without extra passes?
        res = 0
        left, right = 0, len(height) - 1
        leftMax = height[0]
        rightMax = height[-1]
        while(left < right):
            if(leftMax < rightMax):
                left += 1
                leftMax = max(leftMax, height[left])
                res += leftMax - height[left]
            else:
                right -= 1
                rightMax = max(rightMax, height[right])
                res += rightMax - height[right]
        return res
            
            
            





            
            
        
