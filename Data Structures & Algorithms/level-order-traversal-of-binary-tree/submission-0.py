# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        from collections import deque

        queue = deque()
        arr = []

        if root:
            queue.append(root)

        while len(queue) > 0:
            subarr = []
            for i in range(len(queue)):
                curr = queue.popleft()
                subarr.append(curr.val)

                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)

            arr.append(subarr)
        return arr                


        