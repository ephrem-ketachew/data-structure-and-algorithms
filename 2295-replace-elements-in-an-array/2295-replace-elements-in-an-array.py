class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hash_map = defaultdict(int)
        for i, num in enumerate(nums):
            hash_map[num] = i

        for first, last in operations:
            idx = hash_map[first]
            nums[idx] = last
            hash_map[last] = idx

        return nums