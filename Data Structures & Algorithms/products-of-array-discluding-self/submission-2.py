class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Example:
        # index:   0  1  2  3
        # nums  = [1, 2, 4, 6]   <- we READ numbers from here (never changes)
        # res   = [1, 1, 1, 1]   <- we STORE answers here
        res = [1] * len(nums)

        # PASS 1: go left to right
        # Goal: res[i] = product of the numbers in nums to the left of nums[i]
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix         # store the product in res
            prefix *= nums[i]       # include nums[i], ready for the next i

            # i = 0: left of nums[0] is nothing   -> res[0] = 1
            # i = 1: left of nums[1] is [1]       -> res[1] = 1
            # i = 2: left of nums[2] is [1, 2]    -> res[2] = 1 * 2 = 2
            # i = 3: left of nums[3] is [1, 2, 4] -> res[3] = 1 * 2 * 4 = 8

        # res is now [1, 1, 2, 8]   (left products only)

        # PASS 2: go right to left
        # Goal: multiply res[i] by the numbers in nums to the right of nums[i]
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix       # left product (already in res) * right product
            postfix *= nums[i]      # include nums[i], ready for the next i

            # i = 3: right of nums[3] is nothing   -> res[3] = 8 * 1  = 8
            # i = 2: right of nums[2] is [6]       -> res[2] = 2 * 6  = 12
            # i = 1: right of nums[1] is [4, 6]    -> res[1] = 1 * 24 = 24
            # i = 0: right of nums[0] is [2, 4, 6] -> res[0] = 1 * 48 = 48

        # res is now [48, 24, 12, 8]   (left * right)
        return res