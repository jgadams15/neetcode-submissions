class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #Makes most sense to sort first.
        nums.sort()
        # we have O(n^2) time complexity to do this, so we have a nested loop to work with
        # we could set a target that is equal to the inverse of a value
        # if two numbers add to this target, those two and the index we inverse are a tripl
        # how do we make sure theres no duplicates?
        #  sorting helps with this
        # if a value is the same as 
        triplets = []
        for i in range(0, len(nums)):
            # avoids recomputing duplicates
            if i > 0 and nums[i] == nums[i-1]:
                continue
            target = -1 * nums[i]
            left, right = i + 1, len(nums) - 1
            while(left < right):
                sum = nums[left] + nums[right]
                if(sum == target):
                    triplets.append([nums[i], nums[left], nums[right]])
                    left += 1 #continues iteration without infinite loop
                    while(nums[left] == nums[left - 1] and left < right):
                        left += 1
                elif(sum > target):
                    right -= 1
                    while(nums[right] == nums[right + 1] and left < right):
                        right -= 1
                else:
                    left += 1
                    while(nums[left] == nums[left - 1] and left < right):
                        left +=1
        return triplets


