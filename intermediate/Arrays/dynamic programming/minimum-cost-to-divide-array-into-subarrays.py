# 3500. Minimum Cost to Divide Array Into Subarrays - Hard
class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n= len(nums)
        pn = [0] * (n+1)
        pc = [0] *(n+1)

        for i in range(n):
            pn[i+1] = pn[i] + nums[i]
            pc[i+1] = pc[i] + cost[i]
        
        dp = [0] * (n+1)

        for i in range(n-1,-1,-1):
            best = float('inf')
            add = k * (pc[n]-pc[i])

            for j in range(i+1,n+1):
                res = pn[j] * (pc[j]-pc[i]) + dp[j]

                if res < best:
                    best = res
            
            dp[i] = best + add
        
        return dp[0]

        