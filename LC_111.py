# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        leftsubtree = self.minDepth(root.left)
        rightsubtree = self.minDepth(root.right)
        if leftsubtree == 0 or rightsubtree == 0:
            return leftsubtree + rightsubtree + 1
        return min(leftsubtree, rightsubtree) + 1 