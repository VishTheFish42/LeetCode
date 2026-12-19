class Solution(object):
    def maxSubArray(self, nums):
        # initialize max_sum and cur_sum to first element
        max_sum = nums[0]
        cur_sum = nums[0]

        # iterate across each number, starting from second
        for i in range(1, len(nums)):
            cur_sum = max(cur_sum + nums[i], nums[i])
            max_sum = max(max_sum, cur_sum)

        return max_sum

[-2, 1, -3, 4, -1, 2, 1, -5, 4]

max_sum = -1
cur_sum = -1