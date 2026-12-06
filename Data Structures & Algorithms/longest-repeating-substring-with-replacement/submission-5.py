class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        freq = {}
        maxLen = 0
        maxF = 0
        for r in range(len(s)):
            freq[s[r]] = freq.get(s[r], 0) + 1
            maxF = max(freq[s[r]], maxF)
            while r - l + 1 - maxF > k:
                freq[s[l]] -= 1
                l += 1
            maxLen = max(maxLen, r-l+1)
        return maxLen
