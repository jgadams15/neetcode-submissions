class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        # we need to take advantage of the fact that each value in nums is in index
        # fast and slow pointers
        slow = nums[0]
        fast = nums[slow] # we know nums is at least size 2
        while(slow != fast):
            fast = nums[nums[fast]]
            slow = nums[slow]
        
        finder = 0
        while finder != slow:
            finder = nums[finder]
            slow = nums[slow]
        return finder