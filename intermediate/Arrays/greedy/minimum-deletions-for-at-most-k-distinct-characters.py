from collections import Counter 
# 3545. Minimum Deletions for At Most K Distinct Characters - Easy
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hmap = Counter(s)
        temp = sorted(hmap.values())
        l = len(hmap.keys()) 
        if  l < k:
            return 0

        return  sum(temp[:l-k])
