# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    
    def goodNodes(self, root: TreeNode) -> int:
        
        count = []
        def helper(root, prev=-120):
            nonlocal count

            if not root:
                return

            if root.val >= prev:
                count.append(root.val)
            
            prev = max(prev, root.val)

            helper(root.left, prev)
            helper(root.right, prev)
        
        helper(root)
        print(count)
        return len(count)
        