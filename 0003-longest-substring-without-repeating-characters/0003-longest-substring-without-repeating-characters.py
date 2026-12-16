class Solution(object):
    def lengthOfLongestSubstring(self, s):
        if (len(s) <= 1):
            return len(s)
        
        start = 0
        end = 0
        max_length = 1
        s_last_seen_hash = {s[0]: 0}

        for i in range(1, len(s)):
            if (s[i] not in s_last_seen_hash):
                end = i
            else:
                if (start >= (s_last_seen_hash[s[i]] + 1)):
                    end = i
                else:
                    start = s_last_seen_hash[s[i]] + 1

            if (end - start + 1 > max_length):
                max_length = end - start + 1

            s_last_seen_hash[s[i]] = i
        
        return max_length