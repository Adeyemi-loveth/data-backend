##Solve 'Maximum Depth of Binary Tree', 'Invert Binary Tree', 'Kth Largest Element'. Focus on recursion and heaps
def maxDepth(root):
    if not root:
        return 0
    left_depth = maxDepth(root.left)
    right_depth = maxDepth(root.right)
    return 1 + max(left_depth, right_depth)

def invertTree(root):
    if not root:
        return None
    left = invertTree(root.left)
    right = invertTree(root.right)
    root.left, root.right = right, left
    return root
