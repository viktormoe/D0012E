from bst import BST
from balanced_bst import BalancedBST
import random
import time


def experiment(tree_class, data, repetitions=10):
    times = []

    for _ in range(repetitions):
        tree = tree_class()

        start = time.perf_counter()

        for key in data:
            tree.root = tree.insert(tree.root, key)

        times.append(time.perf_counter() - start)

    return sum(times) / len(times)


random.seed(42)

sizes = [100, 250, 500, 800]
c_values = [0.6, 0.7, 0.8, 0.9]

for n in sizes:

    inputs = {
        "Ascending": list(range(n)),
        "Descending": list(range(n - 1, -1, -1)),
        "Random": random.sample(range(n), n)
    }

    for name, data in inputs.items():

        print(f"\nn = {n}, Input = {name}")

        elapsed = experiment(BST, data)
        print(f"Standard BST: {elapsed:.6f} s")

        for c in c_values:
            elapsed = experiment(lambda: BalancedBST(c), data)
            print(f"Balanced BST (c={c}): {elapsed:.6f} s")