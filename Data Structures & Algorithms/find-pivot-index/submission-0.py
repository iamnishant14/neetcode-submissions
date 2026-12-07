class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        total = sum(nums)
        lsum = 0
        for index in range(len(nums)):
            lsum = lsum + nums[index-1] if index >0 else lsum
            rsum = total - lsum - nums[index]
            if lsum == rsum:
                return index
        return -1
