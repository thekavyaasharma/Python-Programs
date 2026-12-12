# 3732. Maximum Product of Three Elements After One Replacement- medium
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first , second = 0,0
        for v in nums:
            i = abs(v)
            if i > first:
                second = first
                first = i
            elif second< i :
                second = i
        return first * second * 10**5

        