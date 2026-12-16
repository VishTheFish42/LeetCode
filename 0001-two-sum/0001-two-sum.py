class Solution(object):
    def twoSum(self, nums, target):
        # length is equal to 2 --> only one possible answer
        if (len(nums) == 2):
            return [0, 1]

        # insert current num with index in hash table if required second number doesn't exist
        nums_hash = {}
        
        for index, num in enumerate(nums):
            if (target - num) in nums_hash:
                return [nums_hash[target - num], index]
            else:
                nums_hash[num] = index