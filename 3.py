def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

class tree:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def znach(root, val):
    if root is None:
        return tree(val)
    if val < root.val:
        root.left = znach(root.left, val)
    else:
        root.right = znach(root.right, val)
    return root

def node(root, result):
    if root:
        node(root.left, result)
        result.append(root.val)
        node(root.right, result)

def tree_sort(arr):
    if not arr:
        return []
    root = None
    for item in arr:
        root = znach(root, item)
    result = []
    node(root, result)
    return result

if __name__ == "__main__":
    numbers = [25, 6556, 9, 89, 45, 33, 65]
    print("\nЧисла до сортировки:", numbers)
    print("\nПузырьком:", bubble_sort(numbers))
    print("Бинарным деревом:", tree_sort(numbers))
    strings = ["банан", "апельсин", "яблоко", "виноград"]
    print("\nСтроки до сортировки:", strings)
    print("\nПузырьком:", bubble_sort(strings))
    print("Бинарным деревом:", tree_sort(strings))
