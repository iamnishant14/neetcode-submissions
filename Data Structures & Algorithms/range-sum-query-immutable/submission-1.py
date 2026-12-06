class NumArray:

    def __init__(self, nums: List[int]):
        self.__nums = nums
        self.__size = len(self.__nums)
        self.__lsum = [0]* self.__size
        for index in range(self.__size):
            self.__lsum[index] = self.__nums[index] + (self.__lsum[index - 1] if index > 0 else 0)

    def sumRange(self, left: int, right: int) -> int:
        return self.__lsum[right] - self.__lsum[left] + self.__nums[left]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)