# 2295. Replace Elements in an Array - Medium
class Solution(object):
    def arrayChange(self, nums, op):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        hmap = {val : indx for indx, val in enumerate(nums)}

        for old , new in op:
            idx = hmap[old]

            nums[idx] = new
            del hmap[old]
            hmap[new] = idx
        return nums

        