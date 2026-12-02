class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        dic = {}
        longest, maxF = 0, 0 
        for r in range(len(s)):
            dic[s[r]] = dic.get(s[r], 0) + 1
            maxF = max(maxF, dic[s[r]])
            while (r - l + 1) - maxF > k and l <= r:
                dic[s[l]] -= 1
                l += 1
            longest = max(longest, r - l + 1)
        return longest