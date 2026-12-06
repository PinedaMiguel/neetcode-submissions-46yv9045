class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        maxLen = 1
        l = 0
        wasGreater = ""
        length = 1
        for r in range(1,len(arr)):
            if arr[r] > arr[r-1] and wasGreater == "T":
                length += 1
                wasGreater = "F"
            elif arr[r] < arr[r-1] and wasGreater == "F":
                length += 1
                wasGreater = "T"
            elif arr[r] > arr[r-1]:
                length = 2
                wasGreater = "F"
            elif arr[r] < arr[r-1]:
                length = 2
                wasGreater = "T"
            else:
                l = r
                length = 1
                wasGreater = None
            maxLen = max(maxLen, length)
        return maxLen