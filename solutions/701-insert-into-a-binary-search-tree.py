#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        newNode = TreeNode(val)

        if not root:
            return newNode

        cur = root
        parent = None

        while cur:
            parent = cur

            if val < cur.val:
                cur = cur.left
            else:
                cur = cur.right

        if val < parent.val:
            parent.left = newNode
        else:
            parent.right = newNode

        return root
#     def __init__(self, val=0, left=None, right=None):
# class TreeNode:
# Definition for a binary tree node.
