def merge(l1: list, l2: list) -> list:
    # O(n)
    out = []
    i, j = 0, 0
    while i < len(l1) or j < len(l2):
        if i < len(l1) and (j >= len(l2) or l1[i] < l2[j]):
            out.append(l1[i])
            i += 1
        else:
            out.append(l2[j])
            j += 1
    return out

def merge_sort(lst: list) -> list:
    # O(nlogn)
    # logn -> doubling needs one more "tree" layer -> logarithmic complexity
    # n -> O(n) for merging the lists
    if (l := len(lst)) <= 1:
        return lst[:]
    if l == 2:
        return [min(lst), max(lst)]
    return merge(
        merge_sort(lst[:l // 2]),
        merge_sort(lst[l // 2:])
    )

# prof solution
def prof_merge(left: list, right: list) -> list:
    """Preconditions: both inputs are sorted.
    Postconditions: returns all items, sorted."""
    out = []
    i, j = 0, 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    return out + left[i:] + right[j:]

def prof_merge_sort(lst: list) -> list:
    """Postconditions: returns a sorted copy."""
    # Base case: lst is tiny
    if len(lst) <= 1:
        return lst
    # Recursive case: sort both sides, then merge them
    mid = len(lst) // 2
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])
    return merge(left, right)


if __name__ == "__main__":
    lst = [9,8,7,6,5,4,3,2,1]
    print(merge_sort(lst))
    print(prof_merge_sort(lst))
    
    from timeit import timeit
    from random import randint
    L = [randint(0, 100000) for _ in range(10000)]
    print(timeit("merge_sort(L)", number=1, globals=globals()))
    print(timeit("sorted(L)", number=1, globals=globals()))