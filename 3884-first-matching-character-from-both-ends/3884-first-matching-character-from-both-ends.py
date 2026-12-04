class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i, j = 0, len(s)

        while i<=j:
            if s[i] == s[len(s)-i-1]:
                return i
            i+=1
            j-=1
        
        return -1