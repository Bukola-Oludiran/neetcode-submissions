class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjList = { i:[] for i in range(numCourses)}

        for start, dest in prerequisites:
            adjList[start].append(dest)

        def dfs(node, adjList, count = numCourses, visit=set()):
            if node in visit:
                return False

            if adjList[node] == []:
                return True

            visit.add(node)
            for nei in adjList[node]:
                if not dfs(nei, adjList, count, visit):
                    return False
            visit.remove(node)
            adjList[node] = []
            return True


        for num in range(numCourses):
            if not dfs(num, adjList):
                return False
            
        return True
            



        