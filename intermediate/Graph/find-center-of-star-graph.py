#1791. Find Center of Star Graph - Easy
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        s = set()
        for row in edges:
            for i in row:
                if i in s:
                    return i
                s.add(i)

        