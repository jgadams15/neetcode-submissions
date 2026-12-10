class Solution:
    def findMin(self, nums: List[int]) -> int:
        # how do we solve this with binary search?
        # we can treat like a circular array
        # we know that the max and min value will be right next to each other.
        # lets say we have the case [3, 4, 5, 6, 1, 2]
        # with left and right pointers
        # if left pointer is > than right pointer, we know we have wrapped around the list
        # we can probably use the division like hashing does
        # index = val % nums.length
        # if left > right, set right = left + nums.length, and left = prevRight
        res = nums[0]
        l, r = 0, len(nums) - 1
        while(l <= r):
            if(nums[l] < nums[r]):
                res = min(res, nums[l])
                break
            m = (l+r) // 2
            res = min(res, nums[m])
            if(nums[m] >= nums[l]):
                l = m + 1
            else:
                r = m - 1
        return res

                
            