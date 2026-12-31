class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        
        if s == "":
            return True
        
        s_pos = 0

        for i in range(len(t)):

            if t[i] == s[s_pos]:
                s_pos += 1
                
                if s_pos > len(s) - 1:
                    return True
            
            else:
                continue

        return False


