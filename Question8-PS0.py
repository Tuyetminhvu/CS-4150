def binarySearch(A, target1, target2, hi, lo):
    if lo == hi:
        return lo

    mid = (lo + hi) // 2

    if target < A[mid]:
        return binarySearch(A, target, mid, lo)
    else:
        return binarySearch(A, target, hi, mid + 1)


A = [1, 2, 3, 4, 5, 6, 7, 8]
result = binarySearch(A, 3, len(A) - 1, 0)

print(result)