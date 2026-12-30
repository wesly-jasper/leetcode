class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        c=Counter(arr)
        for string in arr:
            if c[string]==1:
                k-=1
                if k==0:
                    return string
        return ""