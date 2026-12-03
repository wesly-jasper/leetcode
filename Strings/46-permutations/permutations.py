class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res,temp=[],[]
        def p(i):
            if len(temp)==len(nums):
                res.append(temp[:])
                return
            for i in range(len(nums)):
                if nums[i] not in temp:
                    temp.append(nums[i])
                    p(i)
                    temp.pop()
            return res
        return p(1)