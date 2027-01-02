# 1796. Second Largest Digit in a String - Easy 
class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1
        for i in s:
            if i.isdigit():
                i = int(i)
                if i > first:
                    second = first 
                    first = i
                elif i< first and i > second:
                    second = i
            else:
                continue
        return second 
        