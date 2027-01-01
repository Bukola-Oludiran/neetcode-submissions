class Solution:

    def encode(self, strs: List[str]) -> str:
        deli = "<++%/"
        if strs == [""]:
            return "e"
        string = deli.join(strs)

        ret = [str(ord(x)-4) + "abb" for x in string]
        return "".join(ret)

    def decode(self, s: str) -> List[str]:
        if s == "e":
            return [""]
        deli = "<++%/"
        rem = s.split("abb")
        print(rem)
        ret = [chr(int(x)+4) for x in rem if not x == ""]
        sub = "".join(ret)
        if not sub == "":
            return sub.split(deli)
        return []
        