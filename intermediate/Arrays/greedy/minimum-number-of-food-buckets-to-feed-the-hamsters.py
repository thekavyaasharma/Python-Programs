# 2086. Minimum Number of Food Buckets to Feed the Hamsters - Medium
class Solution:
    def minimumBuckets(self, s: str) -> int:
        res = 0
        s = list(s)
        n = len(s)
        for i in range(n):
            if s[i] =='H':
                if(i>0 and s[i-1]=='B') or (i<n-1 and s[i+1]=='B'):
                    continue
                if(i<n-1 and s[i+1]=='.'):
                    s[i+1]='B'
                    res+=1
                elif (i > 0 and s[i-1]=='.'):
                    s[i-1] = 'B'
                    res+=1
                else:
                    return -1
        return res

        