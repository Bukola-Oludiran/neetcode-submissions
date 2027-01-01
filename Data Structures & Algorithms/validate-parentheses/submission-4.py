class Solution:
    def isValid(self, s: str) -> bool:
        parent = {")": "(", "}": "{", "]": "["}
        arr = []

        for i in s:
            if i in parent.values():
                arr.append(i)
            if i in parent.keys() :
                if arr and arr[-1] == parent[i]:
                    arr.pop()
                else:
                    return False
            # if i == "}":
            #     if arr and arr[-1] == "{":
            #         arr.pop()
            #     else:
            #         return False
            # if i == "]":
            #     if arr and arr[-1] == "[":
            #         arr.pop()
            #     else:
            #         return False
        
        if len(arr) == 0:
            return True
        else:
            return False



