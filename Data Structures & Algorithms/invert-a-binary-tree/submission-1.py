# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def helper(retroot):
            if not retroot:
                return None

            mainroot = TreeNode(retroot.val)
            mainroot.right = helper(retroot.left)
            mainroot.left = helper(retroot.right)
            

            return mainroot

        return helper(root)





        