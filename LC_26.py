class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        l = list(set(nums))
        l.sort()
        for i in range(len(l)):
            nums[i] = l [i]
        return len(l)

        