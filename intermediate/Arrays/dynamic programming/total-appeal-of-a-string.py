# 2262. Total Appeal of A String - Hard
class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last = [-1] * 26
        curr = ans = 0
        for i , ch in enumerate(s):
            c = ord(ch) - ord('a')
            curr -= last[c]+1
            last[c] = i
            curr += last[c]+1
            ans +=curr
        return ans
        