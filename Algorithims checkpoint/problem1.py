def sum_distinct(arr1, arr2):
    total = 0

    for i in arr1:
        found = False
        for j in arr2:
            if i == j:
                found = True
        if not found:
            total += i

    for j in arr2:
        found = False
        for i in arr1:
            if j == i:
                found = True
        if not found:
            total += j

    return total

set1 = [3, 1, 7, 9]
set2 = [2, 4, 1, 9, 3]

result = sum_distinct(set1, set2)
print("Sum of distinct elements:", result)
