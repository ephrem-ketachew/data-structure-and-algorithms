class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        monotone_increasing = monotone_decreasing = True
        for i in range(1, len(nums)):
            if nums[i] < nums[i - 1]:
                monotone_increasing = False
            if nums[i] > nums[i - 1]:
                monotone_decreasing = False

        return monotone_increasing or monotone_decreasing