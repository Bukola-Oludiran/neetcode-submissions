class UnionFind:
    def __init__(self, n):
        self.par = {}
        self.rank = {}

        for i in range(n):
            self.rank[i] = 1
            self.par[i] = i

    def find(self, n):

        if n != self.par[n]:
            self.par[n] = self.find(self.par[n])

        return self.par[n]


    def union(self, p1, p2):

        n, m = self.find(p1), self.find(p2)

        if n == m: 
            return False
        
        if self.rank[m] > self.rank[n]:
            self.par[n] = m
        elif self.rank[n] > self.rank[m]:
            self.par[m] = n
        
        else:
            self.par[m] = n
            self.rank[n] += 1
        return True


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        lenAccounts = len(accounts)

        unionFinder = UnionFind(lenAccounts)

        accountsMap = {}

        for i in range(lenAccounts):
            for value in accounts[i][1:]:
                if value in accountsMap:
                    if accountsMap[value] != i:
                        val = unionFinder.union(i, accountsMap[value])
                else:
                    accountsMap[value] = i



        output = {}    
        for i in range(lenAccounts):
            val = unionFinder.find(i)
            if val in output:
                output[val] = output[val] + accounts[i][1:]
            else:
                 output[val] = accounts[i][1:]


        return [[accounts[x][0]] + sorted(set(output[x])) for x in output]
            
               





    









        





            


       
    
             
        