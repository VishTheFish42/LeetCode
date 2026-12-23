class Solution(object):
    def groupAnagrams(self, strs):
        # hash table: key is string of integers representing character counts, value is list containing strings matching that key
        anagram_hash = {}

        # iterate across each character in each string in strs
        for s in strs:
            # list to hold character frequncies
            s_c_list = [0] * 26
            
            # increment the count of the appropriate characters, store as strings
            for c in s:
                s_c_list[ord(c) - 97] += 1

            # convert list to tuple to store as a key in hash table
            s_c_tuple = tuple(s_c_list)

            # add current string to appropriate entry in hash table
            if s_c_tuple in anagram_hash:
                anagram_hash[s_c_tuple].append(s)
            else:
                anagram_hash[s_c_tuple] = [s]

        return list(anagram_hash.values())


