
def binary_search(lst: list, item: object):
    # precondition: we have an already sorted list
    high, low, mid = len(lst) - 1, 0, len(lst) // 2
    while low <= high:
        if lst[mid] < item:
            low = mid + 1
            mid = (low + high) // 2
        elif lst[mid] > item:
            high = mid - 1
            mid = (low + high) // 2
        else:
            return mid
    return -1
    
def prof_binary_search(lst: list, item: object):
    '''Return the index if item in lst
    or -1 if item is not in lst.
    '''
    # indeterminate if there are duplicates in the list
    lo = 0
    hi = len(lst) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if lst[mid] == target:
            return mid
        elif lst[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

if __name__ == "__main__":
    lst = [3, 8, 12, 17, 21, 25, 31, 38, 42, 47, 53, 60, 66, 71, 79]
    print(binary_search(lst, 53))
    print(binary_search(lst, 54))