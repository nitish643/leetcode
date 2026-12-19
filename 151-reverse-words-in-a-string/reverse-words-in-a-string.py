class Solution:
    def reverseWords(self, s: str) -> str:
        s=s.split()
        p1=0
        p2=len(s)-1
        while p1<=p2:
            s[p1],s[p2]=s[p2],s[p1]
            p1+=1
            p2-=1
        return " ".join(s)