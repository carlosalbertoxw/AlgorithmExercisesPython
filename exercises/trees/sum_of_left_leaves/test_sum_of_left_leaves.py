import pytest

from exercises.common.structures import TreeNode
from exercises.trees.sum_of_left_leaves.sum_of_left_leaves import sum_of_left_leaves


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 9, 20, None, None, 15, 7], 24),  # en distintos niveles: 9 + 15
        ([1], 0),  # la raíz sola no cuenta
        ([], 0),  # árbol vacío
        ([10, 5, None, 3, None, 2], 2),  # cadena hacia la izquierda: solo 2 es hoja
        ([1, None, 2], 0),  # las hojas derechas se ignoran
    ],
)
def test_sum_of_left_leaves(values: list[int | None], expected: int) -> None:
    assert sum_of_left_leaves(TreeNode.from_list(values)) == expected
