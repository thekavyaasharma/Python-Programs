# 3842. Toggle Light Bulbs - Easy
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hmap = {}
        for i in bulbs:
            hmap[i] = hmap.get(i,0)+1
        res = []
        for k in sorted(hmap.keys()):
            if hmap[k] % 2 == 1:
                res.append(k)
        
        return res
        