class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
    
        stack = [] #return value

        for char in tokens:
            
            if char == "+":
                stack.append(stack.pop()+stack.pop())
            
            elif char == "-":
                val1 = stack.pop()
                val2 = stack.pop()
                stack.append(val2-val1)
            
            elif char == "*":
                stack.append(stack.pop()*stack.pop())

            elif char == "/":
                val1 = stack.pop()
                val2 = stack.pop()
                stack.append(int(val2/val1))

            else:
                stack.append(float(char))
        
        return int(stack[-1])
                
