# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def helper(root, l=-1001, y=1001):
            if not root:
                return True

            if root.val >= y:
                return False
            if root.val <= l:
                return False

            return helper(root.left, l=l, y=root.val) and helper(root.right, l=root.val, y=y) 

        return helper(root)






        


        