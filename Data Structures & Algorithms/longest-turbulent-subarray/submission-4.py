class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        maxLen = 1
        l = 0
        sign = -1
        count = 1
        for r in range(1,len(arr)):
            if arr[r] > arr[r-1]:
                count = count + 1 if sign == 0 else 2
                sign = 1
            elif arr[r] < arr[r-1]:
                count = count + 1 if sign == 1 else 2
                sign = 0
            else:
                l = r
                count = 1
                sign = -1
            maxLen = max(maxLen, count)
        return maxLen