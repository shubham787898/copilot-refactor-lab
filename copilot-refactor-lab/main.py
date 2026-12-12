def bubble_sort(numbers):
    # This function has been refactored.
    """
    Sort a sequence of numbers using bubble sort without modifying the original sequence.
    Args:
        numbers: The sequence of numbers to sort.
    Returns:
        A new list containing the numbers in ascending order.
    """
    sorted_numbers = list(numbers)

    for i in range(len(sorted_numbers)):
        for j in range(len(sorted_numbers) - i - 1):
            if sorted_numbers[j] > sorted_numbers[j + 1]:
                sorted_numbers[j], sorted_numbers[j + 1] = (
                    sorted_numbers[j + 1],
                    sorted_numbers[j],
                )

    return sorted_numbers


numbers = [5, 2, 8, 1]
sorted_numbers = bubble_sort(numbers)

print(sorted_numbers)  # [1, 2, 5, 8]
print(numbers)         # [5, 2, 8, 1]
