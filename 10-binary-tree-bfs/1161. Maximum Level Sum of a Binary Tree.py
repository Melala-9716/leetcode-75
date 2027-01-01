# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right



class Solution:
    def maxLevelSum(self, root: Optional[TreeNode]) -> int:
        queue = [root]
        level = 1
        max_sum = float('-inf')
        result = 1

        while queue:
            level_sum = 0
            next_queue = []

            for node in queue:
                level_sum += node.val

                if node.left:
                    next_queue.append(node.left)

                if node.right:
                    next_queue.append(node.right)

            if level_sum > max_sum:
                max_sum = level_sum
                result = level

            queue = next_queue
            level += 1

        return result