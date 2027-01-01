class UnionFind:
    def __init__(self, n):
        self.par = {}
        self.rank = {}

        for i in range(n):
            self.par[i] = i
            self.rank[i] = 1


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
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        unionFinder = UnionFind(n)

        for i in range(len(edges)):
            unionFinder.union(edges[i][0], edges[i][1])


        count = 0
        seen = {}

        for i in range(n):
            par = unionFinder.find(i)

            if not (par in seen):
                count += 1
                seen[par] = True

        return count 

            











        