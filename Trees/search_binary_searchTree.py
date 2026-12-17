class Solution(object):
    def searchBST(self, root, val):
        def fun(root):
            if root:
                if val==root.val:
                    return root
                l=fun(root.left)
                r=fun(root.right)
                return l or r
            else:
                return None
        return fun(root)
        
