# 2301. Match Substring After Replacement - Hard
class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        hmap = [[False] * 128 for _ in range(128)]
        for m in mappings:
            hmap[ord(m[0])][ord(m[1])] = True
        n = len(s)
        m = len(sub)
        for i in range(n-m+1):
            same = True
            for j in range(m):
                a,b = ord(sub[j]), ord(s[i+j])
                if a!=b and not hmap[a][b]:
                    same = False
                    break
            if same :
                return True
        return False
                