class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        prefix = 0
        min_diff, min_idx = float('inf'), 0
        for i in range(n):
            prefix += nums[i]
            left_avg = prefix // (i + 1)
            right_avg = (total - prefix) // (n - i - 1) if (n - i - 1) != 0 else 0
            
            if abs(left_avg - right_avg) < min_diff:
                min_diff = abs(left_avg - right_avg)
                min_idx = i
                
        return min_idx