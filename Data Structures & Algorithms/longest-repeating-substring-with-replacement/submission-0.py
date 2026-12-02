class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        dic = {}
        longest = 0
        for r in range(len(s)):
            dic[s[r]] = dic.get(s[r], 0) + 1
            while (r - l + 1) - dic[max(dic, key=dic.get)] > k and l <= r:
                dic[s[l]] -= 1
                l += 1
            longest = max(longest, r - l + 1)
        return longest