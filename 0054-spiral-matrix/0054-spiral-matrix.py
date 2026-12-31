class Solution(object):
    def spiralOrder(self, matrix):
        # maintain indices to track row and column indices currently being traversed
        m = len(matrix)
        n = len(matrix[0])

        row_l = 0
        row_r = m - 1
        col_l = 0
        col_r = n - 1
        nums = []

        num_round = 0

        # continually spiral until iterated across all numbers
        while (len(nums) < m * n):
            # moving right
            if (num_round % 4 == 0):
                for j in range(col_l, col_r + 1):
                    nums.append(matrix[row_l][j])
                row_l += 1

            # moving down
            if (num_round % 4 == 1):
                for i in range(row_l, row_r + 1):
                    nums.append(matrix[i][col_r])
                col_r -= 1

            # moving left
            if (num_round % 4 == 2):
                for j in range(col_r, col_l - 1, -1):
                    nums.append(matrix[row_r][j])
                row_r -= 1

            # moving up
            if (num_round % 4 == 3):
                for i in range(row_r, row_l - 1, -1):
                    nums.append(matrix[i][col_l])
                col_l += 1

            num_round += 1

        return nums