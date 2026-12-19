class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()
        max_substring = 0
        
        l = 0

        for r in range(len(s)):

            if s[r] in charSet:

                while s[r] in charSet:
                    charSet.remove(s[l])
                    l += 1

                    

            curlength = (r-l) + 1
            max_substring = max(max_substring, curlength) 
            charSet.add(s[r])

        return max_substring
            
            