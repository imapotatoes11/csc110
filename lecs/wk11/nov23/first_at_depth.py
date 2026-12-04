# multivariate recursion

def first_at_depth(obj: list | int, depth: int) -> int:
    if isinstance(obj, int): return None if depth > 0 else obj
    if depth <= 0: return None
    #for i in range(len(obj)):
        #if depth == 1 and isinstance(obj[i], int):
        #    return obj[i]
        #tmp = first_at_depth(obj[i], depth - 1)
    #    if tmp: return tmp
    for item in obj:
        tmp = first_at_depth(item, depth - 1)
        if tmp is not None: return tmp
    return None

def NOWORKING_all_at_depth(obj: list | int, depth: int) -> list:
    if isinstance(obj, int): return None if depth > 0 else obj
    # return [a := first_at_depth(i, depth - 1) for i in obj if a]
    return [a for i in obj if (a := first_at_depth(i, depth - 1)) is not None]
    # doesnt work?

# prof sol
def first_at_depth_prof(obj: list, d: int):
    # Base case: we've found an integer
    # What do we return? (Read below)
    
    # Base case: reached depth 0
    # What do we return?

    # Recursive case: list, depth >= 1
    for item in obj:
        result = first_at_depth(item, d - 1)
        if result is not None:
            return result
    return None

def all_at_depth(obj: list | int, d: int) -> list:
    '''Return a list of every int in obj at depth d.
    >>> all_at_depth(7, 0)
    [7]
    >>> all_at_depth(7, 1)
    []
    >>> all_at_depth([7, 3], 0)
    []
    >>> all_at_depth([7, [1, 2]], 1)
    [7]
    '''
    if isinstance(obj, int): return [] if d > 0 else [obj]
    out = []
    for item in obj:
        result = all_at_depth(item, d - 1)
        if result is not None and result: out += result
    return out

def all_at_depth_prof(obj: list | int, d: int) -> list:
    '''Return a list of every int in obj at depth d.
    >>> all_at_depth(7, 0)
    [7]
    >>> all_at_depth(7, 1)
    []
    >>> all_at_depth([7, 3], 0)
    []
    >>> all_at_depth([7, [1, 2]], 1)
    [7]
    '''
    if isinstance(obj, int) and d == 0:
        return [obj]
    if isinstance(obj, int) or d == 0:
        return []
    result = []
    for item in obj:
        result += all_at_depth(item, d - 1)
    return result


if __name__ == "__main__":
    x = [10, [[20]], [30, 40]]
    print(first_at_depth(x, 1)) # -> 10
    print(first_at_depth(x, 2)) # -> 30
    print(first_at_depth(x, 3)) # -> 20
    print(all_at_depth(x, 2))
    print(all_at_depth_prof(x, 2))
