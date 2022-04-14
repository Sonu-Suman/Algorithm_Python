def binary_search(input_array, value):
    """Your code goes here."""
    max_len = len(input_array) -1
    min_len = 0
    while min_len <= max_len:
        mid = int((min_len + max_len) / 2)
        if input_array[mid] == value:
            return mid
        else:
            if input_array[mid] > value:
                max_len = mid - 1
            else:
                min_len = mid + 1
    return -1


test_list = [1, 3, 9, 11, 15, 19, 29]
test_val1 = 25
test_val2 = 9
print(binary_search(test_list, test_val1))
print(binary_search(test_list, test_val2))