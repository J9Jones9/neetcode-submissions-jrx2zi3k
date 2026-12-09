class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []
        operations = {"+", "-", "*", "/"}
        for i in range(len(tokens)):

            if tokens[i] in operations:
                operand_2 = stack.pop()
                operand_1 = stack.pop()

                if tokens[i] == "+":
                    stack.append(operand_1 + operand_2)

                elif tokens[i] == "-":
                    stack.append(operand_1 - operand_2)
                
                elif tokens[i] == "*":
                    stack.append(operand_1 * operand_2)
                
                else:
                    stack.append(int(operand_1 / operand_2))
            
            else:
                stack.append(int(tokens[i]))

        return stack[-1]
