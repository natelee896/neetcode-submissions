class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = ['+', '-', '*', '/']
        result = 0
        stack = []
        
        for entry in tokens:
            if entry not in ops:
                stack.append(int(entry))
            else:
                right = stack.pop()
                left = stack.pop()
                if entry == ops[0]:
                    stack.append(right + left)
                elif entry == ops[1]:
                    stack.append(left - right)
                elif entry == ops[2]:
                    stack.append(left * right)
                elif entry == ops[3]:
                    stack.append(int(left / right))
            
        return stack[-1]