class Solution:
    def secondHighest(self, s: str) -> int:
        a=[]
        for i in s:
            if i.isdigit() and i not in a:
                a.append(i)
            else:
                continue
        a.sort(reverse=True)
        if len(set(a))<=1:
            return -1
        else:
            return int(a[1])