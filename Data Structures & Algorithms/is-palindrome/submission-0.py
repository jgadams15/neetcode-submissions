class Solution:
    def isPalindrome(self, s: str) -> bool:
        # first we have to manipulate string to remove spaces and cases
        # compare first index of str to last, if equal, continue
        # else return false
       
        # First, clear spaces, uppercases, and nonalphabeticals
        cleaned = ""
        for ch in s:
            if(ch.isalnum()):
                cleaned += ch.lower()
        
        # Next, compare first index to last and move inwards.
        i, j = 0, len(cleaned) - 1 # pointers to front and end of s
        while i < j:
            if cleaned[i] != cleaned[j]:
                return False
            i += 1
            j -= 1
        return True
