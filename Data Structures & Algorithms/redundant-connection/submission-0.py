class UnionFind:
    def __init__(self, n):
        self.par = {}
        self.rank = {}

        for i in range(n):
            self.par[i+1] = i+1
            self.rank[i+1] = 0

    def find(self, n):
        if n != self.par[n]:
            self.par[n] = self.find(self.par[n])
        return self.par[n]

    def union(self, n, m):
        p1, p2 = self.find(n), self.find(m)
        if p1 == p2:
            return False

        if self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
        elif self.rank[p2] > self.rank[p1]:
            self.par[p1] = p2
        else:
            self.par[p2] = p1
            self.rank[p1] += 1

        return True            




class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        num = len(edges)
        redundantConnection = []
        unionFinder = UnionFind(num)

        for edge in edges:
            n,m = edge
            curr = unionFinder.union(n,m)
            if curr == False:
                redundantConnection = edge
            
        return redundantConnection


        
        
        