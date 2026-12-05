class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        longest_str = 0 
             
        s_map = {}

        l = 0

        for r in range(len(s)):
       
            s_map[s[r]] = s_map.get(s[r], 0) + 1
                
            if r - l + 1 - max(s_map.values()) > k:

                s_map[s[l]] = s_map.get(s[l], 0) - 1
                l += 1

            
            longest_str = max(longest_str, r-l +1)
                
        return longest_str

  