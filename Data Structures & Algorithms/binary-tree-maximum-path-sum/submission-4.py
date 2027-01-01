# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = root.val
        def helper(root):
            nonlocal res
            if not root:
                return 0

            left = helper(root.left)
            right = helper(root.right) 
            left = max(left, 0)
            right = max(right, 0)       
            
            res = max(res, right + left + root.val)

            total = max(left, right)
            total += root.val

            return total
        
        helper(root)
        return res
            


        