class Solution:
    def isValid(self, s: str) -> bool:
        arr = []

        for i in s:
            if i == "(":
                arr.append(i)
            if i == "{":
                arr.append(i)
            if i == "[":
                arr.append(i)
            if i == ")" :
                if arr and arr[-1] == "(":
                    arr.pop()
                else:
                    return False
            if i == "}":
                if arr and arr[-1] == "{":
                    arr.pop()
                else:
                    return False
            if i == "]":
                if arr and arr[-1] == "[":
                    arr.pop()
                else:
                    return False
        
        if len(arr) == 0:
            return True
        else:
            return False



