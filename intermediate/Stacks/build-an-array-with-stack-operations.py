# 1441. Build an Array With Stack Operations - Medium
class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        res = [-1] 
        for i in range(1,n+1):
            if i <= target[-1]:
                if i in target:
                    res.append("Push")
                else:
                    res.extend(["Push","Pop"])
        return res[1:]
        