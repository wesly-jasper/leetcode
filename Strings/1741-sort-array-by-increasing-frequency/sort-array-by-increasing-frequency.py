class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        c=Counter(nums)
        def counter(n):
            return (c[n],-n)
        for i in nums:
            nums.sort(key=counter)
        return nums