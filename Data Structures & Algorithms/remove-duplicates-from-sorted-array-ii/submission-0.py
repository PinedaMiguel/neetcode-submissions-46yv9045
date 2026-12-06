class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l, r = 0, 0
        while r < len(nums):
            val = nums[r]
            cnt = 0
            while r < len(nums) and nums[r] == val:
                cnt += 1
                r += 1
            for _ in range(min(cnt, 2)):
                nums[l] = val
                l += 1
        return l