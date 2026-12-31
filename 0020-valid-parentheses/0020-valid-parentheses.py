class Solution(object):
    def isValid(self, s):
        # use stack and parentheses hash
        stack = []
        p_hash = {'(': ')', '[': ']', '{': '}'}


        # iterate across each parentheses
        for p in s:
            # push open parentheses onto stack
            if (p in p_hash):
                stack.append(p)

            else:
                # if closing parentheses matches top of stack -> pop from stack
                if (stack) and (p == p_hash[stack[-1]]):
                    stack.pop()
                # otherwise, parentheses not valid
                else:
                    return False

        # stack not empty -> parentheses not valid
        if (not stack):
            return True

        return False

