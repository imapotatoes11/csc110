"""
1. pivot: select a (random) "pivot" - without loss of generality, take the first item.
2. partition: put items smaller than `pivot` in one list, the rest in a second list
3. recurse: quick sort each of the two smaller lists
4. combine: smaller + [pivot] + bigger
   - the pivot is already in its final place
"""

def quick_sort(lst: list) -> list:
    if len(lst) <= 1: return lst
    pivot = 0
    smaller = [i for i in lst[1:] if i < lst[pivot]]
    larger = [i for i in lst[1:] if i >= lst[pivot]]
    return quick_sort(smaller) + [lst[pivot]] + quick_sort(larger)

"""
worst case: for [9,8,7,6,5,4,3,2,1] (one of smaller/larger is empty every single time (pivot is largest or smallest element))
pivot = lst[0]
1st call: n-1 items (take out pivot=lst[0])
2nd call: n-2 items
3rd call: n-3 items

(n-1) + (n-2) + ... + 1 = n(n-1) / 2 ∈ O(n^2)
uh oh...
"""


if __name__ == "__main__":
    lst = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    print(quick_sort(lst))