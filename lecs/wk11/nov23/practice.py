# double_all(obj): multiply every int in a nested list by 2, by mutating it.
def double_all(obj: list | int) -> None:
    for i in range(len(obj)):
        if isinstance(obj[i], int):
            obj[i] *= 2
        else: double_all(obj[i])
# replace_all(obj, old, new): replace every int equal to old to new, by mutating it
# if lst = [[1, 2], [1, 2]] and other = lst[0], predict then run add_one(other) and print(lst). Explain the output
# Fix the bug:
# for sublist in obj:
#   sublist = sublist + [0]
# was meant to append a 0 to every sublist of a list of lists.


if __name__ == "__main__":
    import pprint
    lst = [1, [2,3,4], [[3,4,5], 6,7],8]
    double_all(lst)
    pprint.pprint(lst)
