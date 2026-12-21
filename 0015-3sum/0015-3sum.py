class Solution(object):
    def threeSum(self, nums):
        # use set to avoid duplicate triplets
        triplet_set = set()

        # implement Two Sum where target = 0 - nums[i]
        for i in range(0, len(nums) - 2):
            nums_hash = {}
            target = 0 - nums[i]

            # store differences in hash table for O(1) lookup and insertion
            for j in range(i + 1, len(nums)):
                if target - nums[j] in nums_hash:
                    triplet_set.add(tuple(sorted([nums[i], nums[j], target - nums[j]])))
                else:
                    nums_hash[nums[j]] = j

        return list(triplet_set)