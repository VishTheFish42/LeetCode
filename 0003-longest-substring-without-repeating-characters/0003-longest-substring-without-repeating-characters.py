class Solution(object):
    def lengthOfLongestSubstring(self, s):
        # hash table mapping character to last seen index, max length
        last_seen_hash = {}
        max_length = 0

        # start and end points for substring
        start = 0
        end = 0

        # iterate across every character in string
        for index, letter in enumerate(s):
            end = index
            # letter seen before at index of at least start -> set start to 1 after last seen index
            if (letter in last_seen_hash) and (last_seen_hash[letter] >= start):
                start = last_seen_hash[letter] + 1
            else:
                max_length = max(max_length, end - start + 1)

            # set the new last seen index of current letter
            last_seen_hash[letter] = index

        return max_length