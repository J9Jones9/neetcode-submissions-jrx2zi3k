class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
         
        n = len(temperatures)
        res = [0] * n

        stack = []        

        for r in range(n):
            while stack and temperatures[r] > temperatures[stack[-1]]:
                i = stack.pop()
                res[i] = r - i
            stack.append(r)

        return res


         




           
        return res
           

        