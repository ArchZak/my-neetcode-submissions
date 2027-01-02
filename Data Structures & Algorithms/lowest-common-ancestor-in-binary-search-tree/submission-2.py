# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """
        given root of a bst (uniq vals) and 2 nodes p and q
        return lca of the two nodes

        lca can be p or q itself, lca being deepest node that has p and q in subtree
        will have at least 2 nodes in tree so answer will exist
        p and q both exist and p != q

        approaches:
            bst traverse as normal
            if curr is smaller than both p and q, go right
            if curr is bhigger than both p and q, go left
            if if bigger than one and smaller than one, that's the answer
        """

        def dfs(curr):
            if not curr:
                return
            if ((curr.val <= p.val) or (curr.val <= q.val)) and ((curr.val >= p.val) or (curr.val >= q.val)):
                return curr
            elif (curr.val < p.val) and (curr.val < q.val):
                return dfs(curr.right)
            else:
                return dfs(curr.left)

        return dfs(root)
            

            