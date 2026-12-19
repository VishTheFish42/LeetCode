class Solution(object):
    def maxSubArray(self, nums):
        # initialize max_sum and cur_sum to first element
        max_sum = nums[0]
        cur_sum = nums[0]

        # iterate across each number, starting from second
        for i in range(1, len(nums)):
            # cur_sum is max of cur_sum + nums[i] and nums[i] (in case sum is negative) to maintain contiguous subarray sum
            # set max_sum accordingly
            cur_sum = max(cur_sum + nums[i], nums[i])
            max_sum = max(max_sum, cur_sum)

        return max_sum