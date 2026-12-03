# tree practice
#BFS level order traversal
from collections import deque

# 🧱 1. Node ka structure
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

# 🌳 2. Sample Tree banana
# Root: 1 -> left: 2, right: 3
# Node 2 -> left: 4, right: 5
# Node 3 -> right: 6
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.right = TreeNode(6)

# 🔍 3. BFS function
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        if root is None :
            return

            
