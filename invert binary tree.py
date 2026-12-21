# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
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
        if self.front==-1:
            return None
        else:
            x=self.q[self.front]
            self.front+=1
            if(len(self.q)==self.front):
                self.front=-1
                self.q=[]
            return x
    def size(self):
        if self.front==-1:
            return 0
        else:
            return len(self.q)-self.front

class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if root is None:
            return None
        ans=[]
        q=queue()
        q.push(root)
        while(q.size()>0):
            
            l=q.size()
            for i in range(l):
                node=q.pop()
                node.left,node.right=node.right,node.left
                
                if node.right!=None:
                    q.push(node.right)
                if node.left!=None:
                    q.push(node.left)
                
        return root