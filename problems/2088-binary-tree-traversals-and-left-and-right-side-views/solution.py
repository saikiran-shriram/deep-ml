from collections import deque
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
def tree_views(values):
    """Return a dict of the six traversals of the tree given in level order."""
    if not values:
        return {
        'preorder': [],
        'inorder': [],
        'postorder': [],
        'levels': [],
        'left_view': [],
        'right_view': []
    }
    root = TreeNode(values[0])
    queue = deque([root]) 
    i = 1       
    while queue and i < len(values):   
        current = queue.popleft()
        if  i < len(values) and values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        if i+1 < len(values) and  values[i+1] is not None:
            current.right = TreeNode(values[i+1])
            queue.append(current.right)
        i += 2
    global pre, ino, post, levels, left_view, right_view
    pre = []
    ino = []
    post = []
    levels = []
    left_view = []
    right_view = []
    
    preorder(root)
    inorder(root)   
    postorder(root)
    levelorder(root)
    leftorder(root)
    rightorder(root)

    solution = {}
    solution['preorder'] = pre
    solution['inorder'] = ino
    solution['postorder'] = post
    solution['levels'] = levels
    solution['left_view'] = left_view
    solution['right_view'] = right_view
    return solution

def preorder(node):
    if not node :
        return
    pre.append(node.val)
    preorder(node.left)
    preorder(node.right)

def inorder(node):
    if node is None:
        return
    inorder(node.left)
    ino.append(node.val)
    inorder(node.right)

def postorder(node):
    if node is None:
        return
    postorder(node.left)
    postorder(node.right)
    post.append(node.val)

def levelorder(root):
    if root is None:
        return []
    queue = deque([root])
    while queue:
        size = len(queue)
        current_level = []
        for i in range(size):
            node = queue.popleft()
            current_level.append(node.val)
            if node.left :
                queue.append(node.left)
            if node.right :
                queue.append(node.right)
        levels.append(current_level)
    return levels

def leftorder(root):
    if root is None:
        return []
    queue = deque([root])
    while queue:
        size = len(queue)
        current_level = []
        for i in range(size):
            node = queue.popleft()
            current_level.append(node.val)
            if node.left :
                queue.append(node.left)
            if node.right :
                queue.append(node.right)
        left_view.append(current_level[0])
    return left_view

def rightorder(root):
    if root is None:
        return []
    queue = deque([root])
    while queue:
        size = len(queue)
        current_level = []
        for i in range(size):
            node = queue.popleft()
            current_level.append(node.val)
            if node.left :
                queue.append(node.left)
            if node.right :
                queue.append(node.right)
        right_view.append(current_level[-1])
    return right_view

        