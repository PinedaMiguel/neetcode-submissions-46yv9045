class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l= 0
        length = 0
        visit = set()
        for r in range(len(s)):
            while s[r] in visit:
                visit.remove(s[l])
                l+=1
            visit.add(s[r])
            newLength = r - l + 1
            if newLength > length:
                length = newLength
        return length
