# 2256. Minimum Average Difference - Medium
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        p = [0] * n
        s = [0] * n
        p[0] = nums[0]
        s[n-1] = 0

        for i in range(1,n):
            p[i] = p[i-1] + nums[i]
        for i in range(n-2,-1,-1):
            s[i] = s[i+1] + nums[i+1]
        
        ans = float('inf')
        res = n
        for i in range(n):
            x = abs((p[i]//(i+1) - (s[i]//(n-i-1)))) if n-i-1>0 else p[i]//(i+1)
            if x < ans:
                res = i
                ans = x
        return res

            

        