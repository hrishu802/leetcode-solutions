# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        a = []
        def fun(root):
            if root == None:
                return
            fun(root.left)
            a.append(root)
            fun(root.right)

        fun(root)
        for i in a:
            if i.val == val:
                return i

        return None
