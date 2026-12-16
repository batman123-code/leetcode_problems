
class queue:
    def __init__(self):
        self.q=[]
        self.front=-1
    def push(self,x):
        if self.front==-1:
            self.q.append(x)
            self.front=0
        else:
            self.q.append(x)
    def pop(self):
        x=self.q[self.front]
        self.front+=1
        if(len(self.q)==self.front):
            self.q=[]
            self.front=-1
        return x
    def size(self):
        if self.front==-1:
            return 0
        else:
            return len(self.q)-self.front





class Solution:
    def canFinish(self, n: int, prerequisites: list[list[int]]) -> bool:
        adjlist=[]
        ans=[]
        indegree=[0]*(n)
        for i in range(n):
            adjlist.append([])
        for a,b in prerequisites:
            indegree[a]+=1
            adjlist[b].append(a)
        q=queue()
        for i in range(n):
            if indegree[i]==0:
                ans.append(i)
                q.push(i)
        while(q.size()>0):
            top=q.pop()
            for x in adjlist[top]:
                indegree[x]-=1
                if indegree[x]==0:
                    q.push(x)
                    ans.append(x)
        if len(ans)==n:
            return True
        else:
            return False