# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def height(self, root):
        if not root:
            return 0

        return(max(1 + self.height(root.right), 1 + self.height(root.left)))

    

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maxd = 0

        def helper(root):
            if not root:
                return 
            nonlocal maxd

            maxd = max(maxd, ((self.height(root.right) + self.height(root.left))))
            helper(root.right)
            helper(root.left)
        
        helper(root)

        return maxd







        