class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # Essentially, we are looking for the longest string with no
        # more than k chars that aren't the same as the rest
        # How can we check this?
        # - Total Chars - Most Freq Chars = k --> In substring
        # 
        count = Counter()
        l, r = 0, 0 
        best = 0
        for r, c in enumerate(s):
            count[c] += 1
            # if the length of the substringr is longer than most freq + k
            # we need to shrink size
            while (r - l + 1) - count.most_common(1)[0][1] > k:
                count[s[l]] -= 1
                l += 1
            best = max(best, r - l + 1)
        return best
            
