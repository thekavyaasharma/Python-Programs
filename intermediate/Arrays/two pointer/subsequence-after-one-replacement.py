# 3983. Subsequence After One Replacement - Medium
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t):
            return False
        n = len(s)
        a, b = 0,0
        for c in t:
            if c==s[a]:
                a+=1
            a = max(a,b+1)
            if c ==s[b]:
                b+=1
            if a==n:
                return True
        return False
        