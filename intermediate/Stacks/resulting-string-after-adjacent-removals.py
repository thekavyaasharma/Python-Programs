# 3561. Resulting String After Adjacent Removals - Medium
class Solution:
    def resultingString(self, s: str) -> str:
        stk = []
        for ch in s:
            if stk:
                a = stk[-1]
                dif = abs(ord(a)-ord(ch))
                if dif==1 or dif == 25:
                    stk.pop()
                    continue
            stk.append(ch)
        res = ""
        for i in stk:
            res+=i
        return res