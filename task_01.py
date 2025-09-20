from typing import Optional

class TreeNode:
    def __init__(self, val: int = 0) -> None:
        self.val = val
        self.left: Optional[TreeNode] = None
        self.right: Optional[TreeNode] = None

def find_min_value(root: Optional[TreeNode]) -> Optional[int]:
    """Знаходить найменше значення у BST дереві"""
    if not root:
        return None

    current = root
    while current.left:
        current = current.left

    return current.val

def create_single_node_tree() -> TreeNode:
    return TreeNode(42)

def create_test_tree() -> TreeNode:
    root = TreeNode(10)
    root.left = TreeNode(5)
    root.right = TreeNode(15)
    root.left.left = TreeNode(2)
    root.left.right = TreeNode(7)
    root.right.left = TreeNode(12)
    root.right.right = TreeNode(20)
    return root

def create_unbalanced_tree() -> TreeNode:
    root = TreeNode(10)
    root.left = TreeNode(8)
    root.left.left = TreeNode(6)
    root.left.left.left = TreeNode(4)
    root.left.left.left.left = TreeNode(1)
    return root

def test_find_min_value() -> None:
    print("Тестування функції find_min_value:")

    print(f"Порожнє дерево: {find_min_value(None)}")

    single_tree = create_single_node_tree()
    print(f"Дерево з одним вузлом: {find_min_value(single_tree)}")

    balanced_tree = create_test_tree()
    print(f"Збалансоване BST: {find_min_value(balanced_tree)}")

    unbalanced_tree = create_unbalanced_tree()
    print(f"Незбалансоване BST: {find_min_value(unbalanced_tree)}")

    right_only = TreeNode(5)
    right_only.right = TreeNode(10)
    right_only.right.right = TreeNode(15)
    print(f"Дерево тільки вправо: {find_min_value(right_only)}")

if __name__ == "__main__":
    test_find_min_value()
