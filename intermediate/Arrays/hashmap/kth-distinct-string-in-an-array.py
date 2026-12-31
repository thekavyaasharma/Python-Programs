# 2053. Kth Distinct String in an Array - Easy
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hmap = dict()
        for s in arr:
            if hmap[s]<1:
                hmap[s] = hmap.get(s,0)+1
        
        res = [k for k, v in hmap.items() if v==1]
        if len(res)<k:
            return ""
        return res[k-1]    