class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res=[]
        c=Counter(nums1)
        for i in nums2:
            if c[i]>0:
                res.append(i)
            c[i]-=1
        return res