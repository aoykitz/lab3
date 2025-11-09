def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

class tree:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def insert(root, val):
    if root is None:
        return tree(val)
    if val < root.val:
        root.left = insert(root.left, val)
    else:
        root.right = insert(root.right, val)
    return root

def inorder_traversal(root, result):
    if root:
        inorder_traversal(root.left, result)
        result.append(root.val)
        inorder_traversal(root.right, result)

def binary_tree_sort(arr):
    if not arr:
        return []
    root = None
    for item in arr:
        root = insert(root, item)
    result = []
    inorder_traversal(root, result)
    return result

if __name__ == "__main__":
    numbers = [25, 6556, 9, 89, 45, 33, 65]
    print("\nЧисла до сортировки:", numbers)
    print("\nПузырьком:", bubble_sort(numbers))
    print("Бинарным деревом:", binary_tree_sort(numbers))
    strings = ["банан", "апельсин", "яблоко", "виноград"]
    print("\nСтроки до сортировки:", strings)
    print("\nПузырьком:", bubble_sort(strings))
    print("Бинарным деревом:", binary_tree_sort(strings))
