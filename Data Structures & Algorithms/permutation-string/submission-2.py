class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        l = 0
        s1_map = {}

        for i in range(len(s1)):
            s1_map[s1[i]] = s1_map.get(s1[i], 0) + 1

        s1_compare = {}

        for r in range(len(s2)):
            s1_compare[s2[r]] = s1_compare.get(s2[r],0) + 1
            
            if r - l + 1 > len(s1):
                s1_compare[s2[l]] = s1_compare.get(s2[l],0) - 1
                if s1_compare[s2[l]] == 0:
                    del s1_compare[s2[l]]
                l += 1
                
            if s1_compare == s1_map:
                return True

        return False



