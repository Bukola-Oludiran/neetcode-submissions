# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        cnt = k
        res = root.val
        
        def helper(root, arr = []):
            nonlocal cnt,res
            if root == None:
                return 

            helper(root.left)
            cnt -= 1
            if cnt == 0:
                res = root.val
                return
            helper(root.right)

        helper(root)

        return res








         






        