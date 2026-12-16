class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        sortedNums = sorted(nums1 + nums2)
        entries = len(sortedNums)
        mid = entries // 2

        if entries % 2 != 0:
            return sortedNums[mid]
        else:
            return (sortedNums[mid - 1] + sortedNums[mid]) / 2