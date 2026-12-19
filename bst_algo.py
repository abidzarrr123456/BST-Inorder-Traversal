import csv
import sys
import time
import random

sys.setrecursionlimit(100000)

class Node:
    def __init__(self, product):
        self.product = product
        self.left = None
        self.right = None

class ProductBST:
    def __init__(self):
        self.root = None

    def insert(self, product):
        new_node = Node(product)
        if self.root is None:
            self.root = new_node
            return
        current = self.root
        while True:
            if product['stars'] < current.product['stars']:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right

    def inorder_recursive(self):
        result = []
        def traverse(node):
            if node is not None:
                traverse(node.left)
                result.append(node.product)
                traverse(node.right)
        traverse(self.root)
        return result

    def inorder_iterative(self):
        result = []
        stack = []
        current = self.root
        while stack or current is not None:
            while current is not None:
                stack.append(current)
                current = current.left
            current = stack.pop()
            result.append(current.product)
            current = current.right
        return result

def load_products(limit, case_type='average'):
    products = []
    with open('amazon_sample.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            products.append({
                'asin': row['asin'],
                'title': row['title'],
                'stars': float(row['stars']),
                'price': row['price']
            })
            if len(products) >= limit:
                break
    if case_type == 'average':
        random.seed(42)
        random.shuffle(products)
    elif case_type == 'worst':
        products.sort(key=lambda x: x['stars'])
    return products

def run_benchmark(sizes, case_type='average'):
    results = []
    sample_sorted = []
    for n in sizes:
        data = load_products(n, case_type)
        bst = ProductBST()
        for item in data:
            bst.insert(item)

        t0 = time.perf_counter()
        res_iter = bst.inorder_iterative()
        t1 = time.perf_counter()
        iter_ms = round((t1 - t0) * 1000, 4)

        t2 = time.perf_counter()
        res_rec = bst.inorder_recursive()
        t3 = time.perf_counter()
        rec_ms = round((t3 - t2) * 1000, 4)

        results.append({
            'n': len(data),
            'iterative_ms': iter_ms,
            'recursive_ms': rec_ms
        })
        if n == max(sizes):
            sample_sorted = res_iter[:15]
    return results, sample_sorted