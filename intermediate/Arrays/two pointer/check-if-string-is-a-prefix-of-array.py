# 1961. Check If String Is a Prefix of Array - Easy
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(s)
        t = 0
        m = len("".join(words))
        if n > m:
            return False
        for i in words:
            x = len(i)
            if t < n  and s[t:t+x]!= i :
                return False
            t+=x
        return True
        