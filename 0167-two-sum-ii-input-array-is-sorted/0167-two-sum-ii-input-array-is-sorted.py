class Solution(object):
    def twoSum(self, numbers, target):
        # two pointers running from opposite sides of numbers
        index1 = 0
        index2 = len(numbers) - 1

        # iterate while index1 < index2
        while (index1 < index2):
            cur_sum = numbers[index1] + numbers[index2]
            
            # return 1-indexed indices if the sum matches
            if (cur_sum == target):
                return [index1 + 1, index2 + 1]
            # sum < target -> move index1 up
            # sum > target -> move index2 down
            elif (cur_sum < target):
                index1 += 1
            else:
                index2 -= 1
        