# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxDepth(self, root):
        def fun(root):
            if root:
                l=fun(root.left)
                r=fun(root.right)
                return max(l,r)+1
            else:
                return 0
        return fun(root)
        