"""Sum of Left Leaves (LeetCode #404).

Dada la raíz de un árbol binario, calcula la suma de todas las hojas
que son hijo izquierdo de su padre.
"""

from exercises.common.structures import TreeNode


def sum_of_left_leaves(root: TreeNode | None) -> int:
    """Devuelve la suma de las hojas izquierdas del árbol.

    Recorrido recursivo: si el hijo izquierdo es una hoja se suma su
    valor; si no, se sigue bajando por ambos lados. La raíz sola no
    cuenta como hoja izquierda.

    Complejidad: O(n) en tiempo, O(h) en espacio por la pila de
    recursión (h = altura del árbol).

    >>> sum_of_left_leaves(TreeNode.from_list([3, 9, 20, None, None, 15, 7]))
    24
    """
    if root is None:
        return 0
    left_sum = root.left.val if _is_leaf(root.left) else sum_of_left_leaves(root.left)
    return left_sum + sum_of_left_leaves(root.right)


def _is_leaf(node: TreeNode | None) -> bool:
    return node is not None and node.left is None and node.right is None
