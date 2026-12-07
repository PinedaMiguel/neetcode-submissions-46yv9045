class Solution:
    def maxTurbulenceSize(self, arr: list[int]) -> int:
        cnt = 1
        sgn = -1
        res = 1
        for i in range(len(arr)-1):
            if arr[i] < arr[i+1]:
                cnt = cnt+1 if sgn != 0 else 2
                sgn = 0
            elif arr[i] > arr[i+1]:
                cnt = cnt+1 if sgn != 1 else 2
                sgn = 1 
            else:
                sgn = -1
                cnt = 1
            res = max(res, cnt)
        return res