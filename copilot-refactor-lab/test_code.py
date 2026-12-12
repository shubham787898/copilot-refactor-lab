import pytest

from main import bubble_sort


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([5, 2, 8, 1], [1, 2, 5, 8]),
        ([3, 3, 1, 2, 3], [1, 2, 3, 3, 3]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([0, -5, 2, -1], [-5, -1, 0, 2]),
    ],
)
def test_bubble_sort(numbers, expected):
    assert bubble_sort(numbers) == expected


def test_bubble_sort_accepts_tuple():
    assert bubble_sort((3, 1, 2)) == [1, 2, 3]


def test_bubble_sort_does_not_modify_original_list():
    numbers = [5, 2, 8, 1]

    bubble_sort(numbers)

    assert numbers == [5, 2, 8, 1]
