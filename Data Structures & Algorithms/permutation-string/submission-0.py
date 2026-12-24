class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # basically we are just checking every substring of s2 = len(s1)
        # If it contains the same characters, we return true
       
        l, r = 0, len(s1) - 1
        # Edge case: len(s1) > len(s2)
        if(len(s1) > len(s2)):
            return False
        count = Counter(s1)
        while r < len(s2):
            if Counter(s2[l:r+1]) == count:
                return True
            r += 1
            l += 1
        return False