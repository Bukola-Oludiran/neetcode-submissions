class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []       
        length = len(temperatures)
        answer = [0] * length

        for i in range(length-1,-1,-1):
            while len(stack) > 0 and stack[-1][0] <= temperatures[i]:
                stack.pop()

            if len(stack) > 0:
                top = stack[-1]
                answer[i] = top[1] - i
            else:
                answer[i] = 0

            stack.append((temperatures[i], i))

        return answer
            


        