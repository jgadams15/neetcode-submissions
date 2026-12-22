class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        l, r = 0, 0
        best = 0
        while (r < len(s)):
            while (s[r] in seen):
                seen.remove(s[l])
                l += 1
            seen.add(s[r])
            best = max(best, len(seen))
            r += 1
        return best