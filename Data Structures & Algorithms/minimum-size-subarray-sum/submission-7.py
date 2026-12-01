class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        length, curr = len(nums)+1, 0
        l = 0
        for r in range(len(nums)):
            curr += nums[r]
            while curr >= target:
                newLength = r - l + 1
                if newLength < length:
                    length = newLength
                curr -= nums[l]
                l += 1
        return length if length != len(nums)+1 else 0

