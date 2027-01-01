# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution: 
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        ancestor = root

        def helper(root, p, q):
            nonlocal ancestor

            if not root:
                return
            
            ancestor = root

            if p.val < q.val:
                if p.val <= ancestor.val and q.val >= ancestor.val:
                    return
                
                if p.val > ancestor.val:
                    helper(root.right, p, q)
                else:
                    helper(root.left, p, q)

            if q.val < p.val:
                if q.val <= ancestor.val and p.val >= ancestor.val:
                    return
                if q.val > ancestor.val:
                    helper(root.right, p, q)
                else:
                    helper(root.left, p, q)

        helper(root, q, p)
        return ancestor





            




        