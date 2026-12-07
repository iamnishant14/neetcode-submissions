class Solution:

    def findMaxLength(self, nums: List[int]) -> int:
        prefix_map = {0: -1}
        prefix_sum = 0
        max_len = 0
        for index, num in enumerate(nums):
            prefix_sum += 1 if num == 1 else -1
            if prefix_sum in prefix_map:
                max_len = max(max_len, index - prefix_map[prefix_sum])
            else:
                prefix_map[prefix_sum] = index
        return max_len