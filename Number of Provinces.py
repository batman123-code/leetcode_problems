class Solution:
    def dsf(self,i,adjmatrix,visited):
        visited[i]=True
        for x in  range (len(adjmatrix)):
            if adjmatrix[i][x]==1 and not visited[x]:
                self.dsf(x,adjmatrix,visited)

    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n=len(isConnected)
        visited=[False]*n
        ans=0
        for x in range(n):
            if not visited[x]:
                self.dsf(x,isConnected,visited)
                ans+=1
        return ans