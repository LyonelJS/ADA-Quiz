def merge(left, right):
    """Merges two already sorted lists."""
    result = []
    i, j = 0, 0

    # Compare elements from both lists and append the smaller one
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append remaining elements from whichever list is not empty
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result

def merge_sort(A):
    """Recursively sorts list A using the Merge Sort algorithm."""
    # Base case: if the list has 0 or 1 element, it's already sorted.
    if len(A) <= 1:
        return A

    # 1. Divide
    mid = len(A) // 2
    left = A[:mid]
    right = A[mid:]

    # 2. Conquer (Recursively sort halves)
    left_sorted = merge_sort(left)
    right_sorted = merge_sort(right)

    # 3. Combine (Merge sorted halves)
    return merge(left_sorted, right_sorted)

# --- Test Cases ---
test_cases = {
    "Test Case 1": [8, 3, 1, 7, 0, 10, 2],
    "Test Case 2": [5, 2, 9, 1, 5, 6],
    "Test Case 3 (almost sorted)": [1, 2, 3, 4, 5, 6, 7]
}

print("--- Merge Sort Test Results ---")
for name, array in test_cases.items():
    sorted_array = merge_sort(array)
    print(f"\n{name}:")
    print(f"  Original Array: {array}")
    print(f"  Sorted Array:   {sorted_array}")