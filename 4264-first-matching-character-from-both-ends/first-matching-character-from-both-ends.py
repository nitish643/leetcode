class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        p1=0;p2=len(s)-1
        while p1<=p2:
            if s[p1]==s[p2]:
                return p1
            p1+=1
            p2-=1
            
        if p1>p2:
            return -1