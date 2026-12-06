class Solution:
    def trap(self, height: List[int]) -> int:
        prefix = []
        suffix =[]
        maxNum= 0
        for n in height:
            maxNum = max(maxNum, n)
            prefix.append(maxNum)
        maxNum = 0
        for i in range(len(height)):
            maxNum = max(maxNum, height[-i-1])
            suffix.append(maxNum)
        suffix.reverse()
        count = 0
        for i in range(len(height)):
            count += max(min(prefix[i],suffix[i])-height[i],0)
        return count
