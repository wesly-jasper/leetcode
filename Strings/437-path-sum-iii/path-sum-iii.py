# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        c=defaultdict(int)
        c[0]=1
        def dfs(node,cur):
            if not node:
                return 0
            cur+=node.val
            res=c[cur-targetSum]
            c[cur]+=1
            res+=dfs(node.left,cur)+dfs(node.right,cur)
            c[cur]-=1
            return res
        return dfs(root,0)