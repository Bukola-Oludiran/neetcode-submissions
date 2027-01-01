# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isInTree(self, root, k):
        if not root:
            return False

        if root.val == k.val:
            return True
            
        return self.isInTree(root.right, k) or self.isInTree(root.left, k)



    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        minAns = root
        def helper(root, p, q):
            nonlocal minAns
            if not root:
                return
            if self.isInTree(root, p) and self.isInTree(root, q):    
                minAns = root
            else:
                return False
            
            helper(root.right, p, q)
            helper(root.left, p, q)

        helper(root, p, q)

        return minAns


            




        