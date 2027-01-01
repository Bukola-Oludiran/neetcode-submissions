class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ["+", "-", "*", "/"]
        stack = []


        for item in tokens:
            if not item in operators:
                stack.append(int(item))
            else:
                val2 = stack.pop()
                val1 = stack.pop()

                if item == "+":
                    stack.append(val1 + val2)
                    print(stack[-1])
                elif item == "-":
                    stack.append(val1 - val2)
                    print(stack[-1])
                elif item == "*":
                    stack.append(val1 * val2)
                    print(stack[-1])
                elif item == "/":
                    if val1 == 0 or val2 == 0:
                        stack.append(0)
                    else:
                        stack.append(int(val1 / val2))
                    print(stack[-1])

            
                
                    
        return stack.pop()


        