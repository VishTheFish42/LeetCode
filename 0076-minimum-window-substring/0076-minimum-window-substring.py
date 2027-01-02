class Solution(object):
    def minWindow(self, s, t):
        # generate hash table for t
        t_hash = Counter(t)
        num_letters = len(t_hash)
        num_reached = 0

        start = 0
        end = 0
        min_length = len(s) + 1
        substring = ''

        s_hash = {}

        # iterate across each character in s
        for i in range(len(s)):
            # add character into s_hash if it is in t_hash
            c = s[i]
            if (c in t_hash):
                if (c in s_hash):
                    s_hash[c] += 1
                else:
                    if (not s_hash):
                        start = i
                    s_hash[c] = 1
                
                # determine whether this character has reached its quota
                if (s_hash[c] == t_hash[c]):
                    num_reached += 1

            # shift start right while the hash table remains valid
            if (num_reached == num_letters):
                cur_c = s[start]
                while (cur_c not in t_hash) or (cur_c in t_hash) and (s_hash[cur_c] > t_hash[cur_c]):
                    if (cur_c in t_hash):
                        s_hash[cur_c] -= 1
                    start += 1
                    cur_c = s[start]
                if (i - start + 1 < min_length):
                    end = i
                    min_length = end - start + 1
                    substring = s[start:(end + 1)]

        return substring

'''
min_length = 5
substring = 'cabwe'
start = 0
end = 4
i = 7
'''