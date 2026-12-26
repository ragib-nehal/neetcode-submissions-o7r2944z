# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # LCA is the defined between two nodes p and q in the tree
        # where the node has both p and q as descendants and we allow the node to be a 
        # descendant of itself
        # Steps: start at the root node, then we can check for a split, if we have a split
        # the current node is our LCA. If not, we can check the right subtree or the left
        # subtree and check for a split between p and q

        curr = root

        while curr: 
            # check if p and q are greater than curr
            if p.val > curr.val and q.val > curr.val:
                curr = curr.right
            # check if p and q are less than curr
            elif p.val < curr.val and q.val < curr.val:
                curr = curr.left
            # otherwise we found our result
            else:
                return curr

    # Time: O(h), where h is the height of the tree, we could also say log(n)
    # Space: O(1), not using any extra space