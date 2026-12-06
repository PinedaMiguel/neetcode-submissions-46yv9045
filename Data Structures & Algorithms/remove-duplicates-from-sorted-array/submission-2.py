class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        non_dups = list(dict.fromkeys(nums))
        for i in range(len(non_dups)):
            nums[i] = non_dups[i]
        return len(non_dups)