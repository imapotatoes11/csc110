"""CSC110 Lab 10: Exercises (Nested Lists and Timing Algorithms)

Complete the TODOs below, in order. See the lab handout for full instructions.

WARNING: Do not modify the comments or variable names in this file except to fill
in the requested answers and to remove a TODO once you have finished a task.
Automated marking scripts will look for these exact names.
"""

from __future__ import annotations

from os import wait
import random
import timeit
from typing import ItemsView

# =============================================================================
# Q1: Tracing nested-list recursion by hand
# =============================================================================
# Trace sum_nested([1, [2, [3, 4], 5], [6, 7], 8]) using a loop accumulation
# table. Assume each recursive call returns the correct sum of its argument.


def sum_nested(nested_list: int | list) -> int:
    """Return the sum of all integers in nested_list.

    DO NOT EDIT THIS FUNCTION!

    >>> sum_nested(5)
    5
    >>> sum_nested([1, [2, 3], [[4]]])
    10
    """
    if isinstance(nested_list, int):
        return nested_list
    else:
        sum_so_far = 0
        for sublist in nested_list:
            sum_so_far += sum_nested(sublist)
        return sum_so_far


# : Fill in the accumulation table for sum_nested([1, [2, [3, 4], 5], [6, 7], 8]).
# | Iteration | sublist            | sum_nested(sublist) | sum_so_far |
# |-----------|--------------------|---------------------|------------|
# | 0         | —                  | —                   | 0          |
# | 1         | 1                  | 1                   | 1          |
# | 2         | [2, [3, 4], 5]     | 14                  | 15         |
# | 3         | [6, 7]             | 13                  | 28         |
# | 4         | 8                  | 8                   | 36         |
# Final return value: 36
# : Why recurse on sublist itself, not on [sublist]?
# If sublist itself is a `list`, recursing on [sublist] will cause the recursive call to iterate through, setting sublist to the original `list`,
# making no progress towards depth


# =============================================================================
# Q2: Recursive functions on nested lists
# =============================================================================
# Implement count_nested and flatten with structural recursion.
# Base case: the argument is an int.
# Recursive step: combine results from each sublist.


def count_nested(nested_list: int | list, target: int) -> int:
    """Return how many times target appears in nested_list.

    >>> count_nested(3, 3)
    1
    >>> count_nested(3, 4)
    0
    >>> count_nested([1, [2, 1], [[1], 3]], 1)
    3
    >>> count_nested([[], [2, []]], 2)
    1
    """
    # : Implement count_nested recursively.
    if isinstance(nested_list, int):
        return int(nested_list == target)
    return sum([count_nested(i, target) for i in nested_list])


# : In comments, name the base case and describe how the recursive step
# combines the counts from each sublist.
# base case: `nested_list` is an integer -> returns 1 if the number is the target, 0 otherwise
# The recursive step sums up a recursive call `count_nested(i, target)` for each element `i` in `nested_list`


def flatten(nested_list: int | list) -> list:
    """Return a new flat list of all integers in nested_list, left to right.

    >>> flatten(7)
    [7]
    >>> flatten([1, [2, 3], [[4]]])
    [1, 2, 3, 4]
    >>> flatten([[], [1, [2]], 3])
    [1, 2, 3]
    """
    # : Implement flatten recursively.
    if isinstance(nested_list, int):
        return [nested_list]
    out = []
    for i in nested_list:
        out.extend(flatten(i))
    return out


# : In comments, name the base case and describe how the recursive step
# combines the flattened sublists.
# base case: `nested_list` is an `int`; the function returns `[nested_list]` (the integer nested in a single list)
# the recursive case iterates through each element in the `nested_list` and adds/extends each result into an output list `out`.


# =============================================================================
# Q3: Mutating a nested list
# =============================================================================
# Implement add_to_all so that it mutates obj in place and returns None.
# Then explain why the buggy version fails.


def add_to_all(obj: list, amount: int) -> None:
    """Add amount to every integer anywhere inside obj. Mutate obj; return None.

    >>> data = [1, [2, 3], [[4]]]
    >>> add_to_all(data, 10)
    >>> data
    [11, [12, 13], [[14]]]
    """
    # : Implement add_to_all with an index-based loop and recursion.
    for i in range(len(obj)):
        if isinstance(obj[i], int):
            obj[i] += amount
        else:
            add_to_all(obj[i], amount)


def add_to_all_buggy(obj: list, amount: int) -> None:
    """Buggy mutating version. DO NOT EDIT -- read and explain instead."""
    for item in obj:
        if isinstance(item, int):
            item = item + amount
        else:
            add_to_all_buggy(item, amount)


# : Why does item = item + amount fail to change obj?
# the line `item = item + amount` increments the iterator variable, which is not a part of obj. the variable `item` is additionally `list | int`, 
#   and integers are immutable, so the line would simply reassign the iterator variable instead of reassigning the itegers within `obj`
# : Why does the recursive call on a sublist still mutate that sublist?
# recursive calls are given a pointer variable, so they modify the same memory address(es) as the elements in the original list


# =============================================================================
# Q4: Predicting growth before you measure
# =============================================================================
# Part A: for each function below, write Big-O and the predicted doubling ratio.
# DO NOT EDIT THESE THREE FUNCTIONS -- only fill in the TODO comments after them.


def linear_scan(lst: list) -> int:
    """Return the number of positive values in lst."""
    count = 0
    for x in lst:
        if x > 0:
            count += 1
    return count


def nested_pairs(lst: list) -> int:
    """Return how many index pairs (i, j) with i < j have lst[i] > lst[j]."""
    count = 0
    n = len(lst)
    for i in range(n):
        for j in range(i + 1, n):
            if lst[i] > lst[j]:
                count += 1
    return count


def keep_halving(n: int) -> int:
    """Return how many times n can be halved with // before reaching 0."""
    steps = 0
    while n > 0:
        n = n // 2
        steps += 1
    return steps


# : linear_scan -- Big-O: O(n) ; doubling ratio: 2
# : nested_pairs -- Big-O: O(n^2) ; doubling ratio: 4
# : keep_halving -- Big-O: O(log n) ; doubling ratio: 1
#      (for keep_halving, n is the integer input, not a list length)


# Provided sorting algorithms for Parts B and for Exercise 5.
# DO NOT EDIT THESE FUNCTIONS.


def insertion_sort(lst: list) -> None:
    """Sort lst in non-decreasing order, in place."""
    for i in range(1, len(lst)):
        j = i
        while j > 0 and lst[j - 1] > lst[j]:
            lst[j - 1], lst[j] = lst[j], lst[j - 1]
            j -= 1


def merge(lst1: list, lst2: list) -> list:
    """Return a sorted list with the items of sorted lists lst1 and lst2."""
    result = []
    i = 0
    j = 0
    while i < len(lst1) and j < len(lst2):
        if lst1[i] <= lst2[j]:
            result.append(lst1[i])
            i += 1
        else:
            result.append(lst2[j])
            j += 1
    result.extend(lst1[i:])
    result.extend(lst2[j:])
    return result


def merge_sort(lst: list) -> list:
    """Return a new list containing the items of lst in non-decreasing order."""
    if len(lst) < 2:
        return lst[:]
    mid = len(lst) // 2
    return merge(merge_sort(lst[:mid]), merge_sort(lst[mid:]))


# : On random lists, predicted doubling ratio for insertion_sort: ~4
# : On random lists, predicted doubling ratio for merge_sort: ~2 (slightly above 2)
# : Brief reason for each prediction.
# - insertion_sort is O(n^2) on a high-entropy (uniformly random) list, so doubling n multiplies work by 2^2 = 4
# - merge_sort is O(n log n) -> doubling n doubles the linear work and adds 1 extra recursion level.
# : Why can two O(n log n) algorithms still differ by a large constant?
# Big-O drops constant factors and lower-order terms. At extremely large values, the growth in time complexity is
# attributed primarily to the highest-degree element


# =============================================================================
# Q5: Time trials -- a doubling experiment
# =============================================================================


def time_sort(sort_function, n: int, repeats: int = 5) -> float:
    """Return the minimum of several times (seconds) to sort a random list of length n.

    Build the random list outside the timed region. Use timeit.repeat with
    number=1 and repeat=repeats, timing sort_function on a copy of that list
    so in-place sorts do not affect later repeats. Return min(...) of the times.
    """
    # : Create a random list using random.randint
    data = [random.randint(0, n) for _ in range(n)]
    # Here is the line that times the sorting function:
    times = timeit.repeat(lambda: sort_function(data.copy()), number=1, repeat=repeats)
    # : Return the minimum time it took to sort that random list
    return min(times)


def doubling_experiment(sort_function, sizes: list[int],
                        repeats: int = 5) -> list[tuple[int, float]]:
    """Return [(n, seconds), ...] for each n in sizes, using time_sort."""
    # : Implement by calling time_sort for each size.
    return [(n, time_sort(sort_function, n, repeats)) for n in sizes]
    pass


# : After running the experiment, fill in measured times and ratios.
# Use sizes [500, 1000, 2000, 4000] for both algorithms.
# | n    | insertion_sort (s) | ratio | merge_sort (s) | ratio |
# |------|--------------------|-------|----------------|-------|
# | 500  | 0.00318            |  —    | 0.00039        |  —    |
# | 1000 | 0.01191            |  3.75 | 0.00085        |  2.18 |
# | 2000 | 0.05345            |  4.49 | 0.00193        |  2.27 |
# | 4000 | 0.23444            |  4.39 | 0.00405        |  2.10 |
#
# : Do the ratios match your Exercise 4 predictions? Explain differences.
# yes. `insertion_sort` is O(n^2), so doubling n gives ratios near 4 (3.75, 4.49, 4.39),
# and merge sort is O(n log n) so doubling n gives ratios slightly above 2 (2.18, 2.27, 2.10).
# small differences come from inconsistencies in processor speed and background processes.
# : At n = 4000, about how many times faster is merge_sort than insertion_sort?
# At n = 4000, merge_sort is about 57.9 times faster.
# : Why doesn't Big-O alone say which algorithm is faster at a particular small n?
# Big-O hides constant factors and lower-order terms. it only describes asymptotic growth
# as n approaches infinity. at a small n, an algorithm with a larger time complexity could win over
# a more efficient algorithm by chance.
# : If one ratio looks wrong, what should you check in the experiment first?
# First check for background system usage, then verify the list is being copied before each
# timed run (so the function isn't accidentally sorting an already sorted list), and that
# list creation isn't inside the timed region.


# =============================================================================
# Quick checks -- run this file to inspect your results
# =============================================================================
# Keep calls inside this guard so importing this module for tests does not
# execute timing experiments or prevent individual functions from being graded.
if __name__ == "__main__":
    q1_total = sum_nested([1, [2, [3, 4], 5], [6, 7], 8])
    q2_count = count_nested([1, [2, 1], [[1], 3]], 1)
    q2_flat = flatten([1, [2, 3], [[4]]])
    q3_data = [1, [2, 3], [[4]]]
    add_to_all(q3_data, 10)
    print("Q1 sum_nested:", q1_total)
    print("Q2 count_nested:", q2_count)
    print("Q2 flatten:", q2_flat)
    print("Q3 add_to_all:", q3_data)

    # Q5 may take a little while: insertion_sort on n=4000 with several repeats
    # is intentionally slow enough to see the doubling pattern.
    sizes = [500, 1000, 2000, 4000]
    print("Q5 insertion_sort times:", doubling_experiment(insertion_sort, sizes))
    print("Q5 merge_sort times:", doubling_experiment(merge_sort, sizes))
