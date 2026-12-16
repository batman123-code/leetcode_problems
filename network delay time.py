class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        from heapq import heappush,heappop
        distance=[float('inf')]*(n+1)
        heap=[]
        adjlist=[]
        for i in range(n+1):
            adjlist.append([])
        for ed in times:
            x=ed[0]
            y=ed[1]
            w=ed[2]
            adjlist[x].append([y,w])
        distance[k]=0
        heappush(heap,[distance[k],k])
        while(len(heap)>0):
            d,u=heappop(heap)
            for v,w in adjlist[u]:
                if distance[u]+w<distance[v]:
                    distance[v]=distance[u]+w
                    heappush(heap,[distance[v],v])
        ans=max(distance[1:])
        if ans==float("inf"):
            return -1
        else:
            return ans