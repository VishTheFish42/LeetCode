class Solution(object):
    def threeSum(self, nums):
        # use set to avoid duplicate triplets
        triplet_set = set()

        # sort nums so that we can just append lists in numerical order
        nums = sorted(nums)

        # implement Two Sum with two pointers where target = 0 - nums[i]
        for i in range(0, len(nums) - 2):
            # skip current iteration if it matches the previous iteration (unnecessary checking)
            if (i != 0) and (nums[i] == nums[i - 1]):
                continue

            # set target and j/k indices
            target = 0 - nums[i]
            j = i + 1
            k = len(nums) - 1

            # adjust pointers based on the sum
            while (j < k):
                if (nums[j] + nums[k] == target):
                    triplet_set.add(tuple([nums[i], nums[j], nums[k]]))
                    j += 1
                    k -= 1
                elif (nums[j] + nums[k] > target):
                    k -= 1
                else:
                    j += 1

        return list(triplet_set)