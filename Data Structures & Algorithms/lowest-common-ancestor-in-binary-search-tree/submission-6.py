# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        pending = [root] if root else []
        parents = {}
        # nodes = {root.val: root} if root else {}
        nodes = {}
        while pending:
            queued = []
            for node in pending:
                if node.left:
                    queued.append(node.left)
                    parents[node.left.val] = node.val
                if node.right:
                    queued.append(node.right)
                    parents[node.right.val] = node.val
                nodes[node.val] = node
            pending = queued
     
        p = p.val
        q = q.val
        left = set([p])
        right = set([q])

        while True:
            p = parents[p] if p in parents else p
            q = parents[q] if q in parents else q
            left.add(p)
            right.add(q)
            intersection = left.intersection(right)
            if intersection:
                return nodes[list(intersection)[0]]