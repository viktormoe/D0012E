from bst2 import BST
from balanced_bst2 import BalancedBST
import random
import time
import sys


def experiment(tree, data):
    start = time.perf_counter()

    for key in data:
        tree.root = tree.insert(tree.root, key)

    return time.perf_counter() - start


random.seed(42)

sys.setrecursionlimit(100000)

sizes = [100, 250, 500, 800, 100000]
c_values = [0.6, 0.7, 0.8, 0.9]

for n in sizes:

    ascending = list(range(n))
    descending = list(range(n - 1, -1, -1))
    shuffled = random.sample(range(n), n)

    for data in [ascending, descending, shuffled]:

        print("\nn =", n)

        print("Standard BST:", experiment(BST(), data))

        for c in c_values:
            print("Balanced BST:", c, experiment(BalancedBST(c), data))
