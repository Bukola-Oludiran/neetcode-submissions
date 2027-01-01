class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        memo = {}
        for st in strs:
            ident = ''.join(sorted(st))
            if ident in memo:
                memo[ident].append(st)
            else: 
                memo[ident] = [st]
        return [memo[i] for i in memo]
        