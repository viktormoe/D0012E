class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.size = 1

def size(node):
    if node is None:
        return 0
    else:
        return node.size

def update_size(node):
    if node is not None:
        node.size = 1 + size(node.left) + size(node.right)

def insert(node, value):
    if node is None:
        return Node(value)
    if value < node.value:
        node.left = insert(node.left, value)
    elif value > node.value:
        node.right = insert(node.right, value)

    update_size(node)
    return node

def extract(node, values):
#node is the root of a subtree, values is a list of values
    if node is not None:
        extract(node.left, values)
        values.append(node.value)
        extract(node.right, values)

def create_balanced_tree(values, start, end):
    if start > end:
        return None
    
    mid = (start + end) // 2

    node = Node(values[mid])
    node.left = create_balanced_tree(values, start, mid - 1)
    node.right = create_balanced_tree(values, mid + 1, end)
    update_size(node)

    #so we dont lose the root node
    return node

def insert_balanced(node, value, c):
    if node is None:
        return Node(value)

    if value < node.value:
        node.left = insert_balanced(node.left, value, c)

    elif value > node.value:
        node.right = insert_balanced(node.right, value, c)

    else:
        return node

    update_size(node)

    if size(node.left) > c * node.size or size(node.right) > c * node.size:
        keys = []
        extract(node, keys)

        node = create_balanced_tree(keys, 0, len(keys) - 1)

    return node