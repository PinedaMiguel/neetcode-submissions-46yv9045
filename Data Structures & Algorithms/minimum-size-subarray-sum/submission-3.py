class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        minLen = len(nums)+1
        l = 0
        total = 0
        for r in range(len(nums)):
            total += nums[r]
            while total >= target:
                if r - l + 1 < minLen:
                    minLen = r - l + 1
                total -= nums[l]
                l += 1

        return minLen if minLen != len(nums)+1 else 0
                