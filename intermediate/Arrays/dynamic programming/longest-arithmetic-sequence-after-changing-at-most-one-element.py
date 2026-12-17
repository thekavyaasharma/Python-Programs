# 3872. Longest Arithmetic Sequence After Changing At Most One Element - Medium
class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        left = [2]*n
        left[0]=1
        for i in range(2,n):
            if nums[i] - nums[i-1] ==  nums[i-1] - nums[i-2]:
                left[i]= left[i-1]+1
        right = [2]*n
        right[-1]=1
        for i in range(n-3,-1,-1):
            if nums[i+1]-nums[i]== nums[i+2]-nums[i+1]:
                right[i] = right[i+1]+1
        ans = max(max(left), max(right))
        for i in range(n-1):
            ans = max(ans, left[i]+1)
        for i in range(1,n):
            ans = max(ans, right[i]+1)
        
        for i in range(1,n-1):
            dif = nums[i+1]-nums[i-1]
            if dif%2 != 0:
                continue
            step = dif//2
            l_len = left[i-1] if i >= 2 and nums[i-1]- nums[i-2] == step else 1
            r_len = right[i+1] if i+2 < n and nums[i+2] - nums[i+1] == step else 1

            ans = max(ans, l_len + r_len +1)
        return ans