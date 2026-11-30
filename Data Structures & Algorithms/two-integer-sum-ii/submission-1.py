class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # important note: list is sorted!
        # this means we can maybe figure out with a binary search type method.
        # add first and last index
        # if greater than target, move last index backwards
        # else, move first index forward.
        # continue until you find the key
        i, j = 0, len(numbers) -1
        while(i < j):
            sum = numbers[i] + numbers[j]
            if(sum == target):
                return [i + 1, j + 1]
            elif(sum > target):
                j -= 1
            else:
                i += 1
        return []
                