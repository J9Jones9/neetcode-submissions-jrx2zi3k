class Solution:
    def isValid(self, s: str) -> bool:
        

        closingMatch = {")": "(", "}": "{", "]": "["}
        opening = {"(", "{", "["}
        stack = []

        for i in range(len(s)):
            if s[i] in opening:
                stack.append(s[i])
            else:
                if stack == []:
                    return False
                if closingMatch[s[i]] != stack.pop():
                    return False

        if stack == []:
            return True
        return False
