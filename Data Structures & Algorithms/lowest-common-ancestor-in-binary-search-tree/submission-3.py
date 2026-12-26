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
        nodes = {}
        while pending:
            queued = []
            # print('parents', parents)
            for node in pending:
                if node.left:
                    queued.append(node.left)
                    # nodes[node.left.val] = node.val
                    nodes[node.left.val] = node
                    parents[node.left] = node
                    # parents[node.left.val] = node
                if node.right:
                    queued.append(node.right)
                    # nodes[node.right.val] = node.val
                    nodes[node.right.val] = node
                    parents[node.right] = node
                    # parents[node.right.val] = node
            pending = queued

        
        # left = set([parents[p]])
        # right = set([parents[q]])
        # while True:
        #     intersection = left.intersection(right)
        #     if intersection:
        #         return list(intersection)[0]
        #     p = parents[p]
        #     q = parents[q]
        #     left.add(p)
        #     right.add(q)
     
        left = set([p])
        right = set([q])

        while True:
            p = parents[p] if p in parents else p
            q = parents[q] if q in parents else q
            left.add(p)
            right.add(q)
            intersection = left.intersection(right)
            if intersection:
                return list(intersection)[0] 