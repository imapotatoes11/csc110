
def bubble_sort(lst: list) -> list:
    # this is exchange sort? not bubble sort
    # (not comparing adjacent pairs)
    lst = lst[:]
    for i in range(len(lst)):
        for j in range(i, len(lst)):
            if lst[i] > lst[j]:
                lst[i], lst[j] = lst[j], lst[i]
    return lst

def prof_bubble_sort(lst: list) -> None:
    """Sort lst in non-decreasing order, in place.
    
    preconditions:
        - the items of lst can be compared with >
    
    postconditions:
        - lst has the same items as before, in sorted order
    """
    n = len(lst)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if lst[j] > lst[j + 1]:
                lst[j + 1], lst[j] = lst[j], lst[j + 1]


# def bubble_sort(lst: list) -> list: return ([(t := lst[i], lst.__setitem__(i, lst[j]), lst.__setitem__(j, t)) for i in range(len(lst)) for j in range(i, len(lst)) if lst[i] > lst[j]], lst)[1]


if __name__ == "__main__":
    lst = [7, 3, 9, 2, 6]
    print(bubble_sort(lst))
    prof_bubble_sort(lst)
    print(lst)