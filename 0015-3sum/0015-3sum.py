class Solution(object):
    def threeSum(self, nums):
        # use set to avoid duplicate triplets
        triplet_set = []

        # sort nums so that we can just append lists in numerical order
        nums.sort()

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
                    triplet_set.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1

                    # adjust j so that we see a new number
                    while (j < k) and (nums[j] == nums[j - 1]):
                        j += 1
                elif (nums[j] + nums[k] > target):
                    k -= 1
                else:
                    j += 1

        return list(triplet_set)