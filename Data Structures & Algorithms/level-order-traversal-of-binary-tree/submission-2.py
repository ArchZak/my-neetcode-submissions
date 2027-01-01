# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        """
        given the root of a binary tree
        return level order of tree as nested lists (so each i is nodes in that level l->r)

        tree can be empty
        each sublist needs to be left to right

        approaches:
            naturally fits bfs
            we have the while loop for our deque
            we do a for loop on that deque and treat that as l-r
            keep doing that until entire tree is done
        """
        if not root:
            return []
        queue = deque([root])
        visited = set()
        answer = []

        while queue:
            temp = []
            neighbors = []
            while queue:
                curr = queue.popleft()
                temp.append(curr.val)
                if curr.left:
                    neighbors.append(curr.left)
                if curr.right:
                    neighbors.append(curr.right)
            answer.append(temp)
            for n in neighbors:
                queue.append(n)
        
        return answer