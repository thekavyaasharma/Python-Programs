# 867. Transpose Matrix - Easy
class Solution:
    def transpose_matrix(self,m):
        r = len(m)
        c = len(m[0])
        res = [[0]*r for _ in range(c)]

        for i in range(r):
            for j in range(c):
                res[j][i] = m[i][j]
        return res