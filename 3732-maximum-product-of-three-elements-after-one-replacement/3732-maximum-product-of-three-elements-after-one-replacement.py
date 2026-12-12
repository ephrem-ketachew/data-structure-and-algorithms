class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        MAX_NUM = 10 ** 5
        first_max = second_max = float('-inf')
        for num in nums:
            if abs(num) > first_max:
                second_max = first_max
                first_max = abs(num)
            elif abs(num) > second_max:
                second_max = abs(num)

        return first_max * second_max * MAX_NUM

        