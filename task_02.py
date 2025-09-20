from typing import Optional

class TreeNode:
    def __init__(self, val: int = 0) -> None:
        self.val = val
        self.left: Optional[TreeNode] = None
        self.right: Optional[TreeNode] = None

def sum_tree_values(root: Optional[TreeNode]) -> int:
    """Обчислює суму всіх значень у дереві"""
    if not root:
        return 0

    return root.val + sum_tree_values(root.left) + sum_tree_values(root.right)

def create_negative_values_tree() -> TreeNode:
    root = TreeNode(10)
    root.left = TreeNode(-5)
    root.right = TreeNode(3)
    root.left.left = TreeNode(-2)
    root.left.right = TreeNode(8)
    return root

def create_unbalanced_tree() -> TreeNode:
    root = TreeNode(1)
    root.right = TreeNode(2)
    root.right.right = TreeNode(3)
    root.right.right.right = TreeNode(4)
    root.right.right.right.right = TreeNode(5)
    return root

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

def test_sum_tree_values() -> None:
    print("Тестування функції sum_tree_values:")

    print(f"Порожнє дерево: {sum_tree_values(None)}")

    single_tree = create_single_node_tree()
    print(f"Дерево з одним вузлом (42): {sum_tree_values(single_tree)}")

    balanced_tree = create_test_tree()
    print(f"Збалансоване BST (2+5+7+10+12+15+20): {sum_tree_values(balanced_tree)}")

    negative_tree = create_negative_values_tree()
    print(f"Дерево з від'ємними (-2-5+8+10+3): {sum_tree_values(negative_tree)}")

    unbalanced_tree = create_unbalanced_tree()
    print(f"Незбалансоване дерево (1+2+3+4+5): {sum_tree_values(unbalanced_tree)}")

    zero_tree = TreeNode(0)
    zero_tree.left = TreeNode(5)
    zero_tree.right = TreeNode(-5)
    print(f"Дерево з нулем (0+5-5): {sum_tree_values(zero_tree)}")

if __name__ == "__main__":
    test_sum_tree_values()
