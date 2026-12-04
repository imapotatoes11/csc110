# =================================================
# double_all(obj): multiply every int in a nested list by 2, by mutating it.
def double_all(obj: list | int) -> None:
    for i in range(len(obj)):
        if isinstance(obj[i], int):
            obj[i] *= 2
        else: double_all(obj[i])

# prof solution
def double_all_prof_sol(obj: list):
    '''Mutate obj, a nested list, by multiplying
    every int it contains by 2.'''

    # Note: nested list, not flat list!
    if isinstance(obj, int):
        return obj * 2
    for index in range(len(obj)):
        obj[index] = double_all(obj[index])
    return obj

        # doesnt work (??)
# =================================================
# replace_all(obj, old, new): replace every int equal to old to new, by mutating it
def replace_all(obj: list | int, old: int, new: int) -> None:
    for i in range(len(obj)):
        if isinstance(obj[i], int):
            obj[i] = new if obj[i] == old else obj[i]
        else: replace_all(obj[i])


# prof sol
def replace_all_prof_sol(obj: list, old, new):
    '''Replace every int = old in obj, a nested
    list, with new.'''

    # Nested list again!
    pass
# =================================================
# if lst = [[1, 2], [1, 2]] and other = lst[0], predict then run add_one(other) and print(lst). Explain the output


# prof sol
def add_one(obj: list):
    if isinstance(obj, int):
        return obj + 1
    for index in range(len(obj)):
        obj[index] = add_one(obj[index])
    return obj

# =================================================
# Fix the bug:
# for sublist in obj:
#   sublist = sublist + [0]
# was meant to append a 0 to every sublist of a list of lists.


if __name__ == "__main__":
    import pprint
    lst = [1, [2,3,4], [[3,4,5], 6,7],8]
    # double_all(lst)
    pprint.pprint(lst)
