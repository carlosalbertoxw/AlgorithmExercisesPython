"""Estructuras de datos compartidas entre ejercicios.

Definición estándar de LeetCode para árboles binarios, con un helper
para construirlos desde listas de Python (útil en los tests).
"""

from collections import deque
from typing import Self


class TreeNode:
    """Nodo de un árbol binario."""

    def __init__(
        self,
        val: int = 0,
        left: Self | None = None,
        right: Self | None = None,
    ):
        self.val = val
        self.left = left
        self.right = right

    @classmethod
    def from_list(cls, values: list[int | None]) -> Self | None:
        """Construye un árbol desde su recorrido por niveles (formato de LeetCode).

        `None` indica que no hay nodo en esa posición.

        >>> root = TreeNode.from_list([3, 9, 20, None, None, 15, 7])
        >>> root.val, root.left.val, root.right.left.val, root.right.right.val
        (3, 9, 15, 7)
        >>> TreeNode.from_list([]) is None
        True
        """
        if not values or values[0] is None:
            return None
        root = cls(values[0])
        pending = deque([root])
        children = iter(values[1:])
        while pending:
            node = pending.popleft()
            for side in ("left", "right"):
                val = next(children, None)
                if val is not None:
                    child = cls(val)
                    setattr(node, side, child)
                    pending.append(child)
        return root
