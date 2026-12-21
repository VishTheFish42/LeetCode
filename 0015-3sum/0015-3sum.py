class Solution(object):
    def threeSum(self, nums):
        # use set to avoid duplicate triplets
        triplet_set = set()

        # sort nums so that we can just append lists in numerical order
        nums = sorted(nums)

        # implement Two Sum where target = 0 - nums[i]
        for i in range(0, len(nums) - 2):
            nums_hash = {}
            target = 0 - nums[i]

            # store differences in hash table for O(1) lookup and insertion
            for k in range(i + 1, len(nums)):
                if target - nums[k] in nums_hash:
                    triplet_set.add(tuple([nums[i], target - nums[k], nums[k]]))
                else:
                    nums_hash[nums[k]] = k

        return list(triplet_set)