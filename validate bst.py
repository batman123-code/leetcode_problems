class Solution:
    def check(self,root,mn,mx):
        if root is None:
            return True
        if root.val<mn or root.val>mx:
            return False
        checkleft=self.check(root.left,mn,root.val-1)
        checkright=self.check(root.right,root.val+1,mx)
        return checkleft and checkright
    def isValidBST(self, root: TreeNode | None) -> bool:
        return self.check(root,-1000000,1000000)
        