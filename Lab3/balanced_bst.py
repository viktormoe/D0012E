from bst import Node, BST


class BalancedBST(BST):
    def __init__(self, c):
        super().__init__()
        self.c = c

    def size(self, node):
        if node is None:
            return 0
        return node.size

    def _insert(self, node, key):
        if node is None:
            return Node(key)

        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)

        node.size = 1 + self.size(node.left) + self.size(node.right)

        if (self.size(node.left) > self.c * node.size or
            self.size(node.right) > self.c * node.size):

            keys = []
            self.inorder(node, keys)
            node = self.rebuild(keys)

        return node

    def inorder(self, node, keys):
        if node is not None:
            self.inorder(node.left, keys)
            keys.append(node.key)
            self.inorder(node.right, keys)

    def rebuild(self, keys):
        if not keys:
            return None

        mid = len(keys) // 2

        node = Node(keys[mid])
        node.left = self.rebuild(keys[:mid])
        node.right = self.rebuild(keys[mid + 1:])
        node.size = len(keys)

        return node