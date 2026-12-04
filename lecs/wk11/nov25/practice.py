# depth_of(obj, x): return the depth of the first x in obj (reading left to right)
def depth_of(obj: list | int, x: int, d = 0) -> int | None:
    '''Return the depth of the first occurrence
    of x or None if x is not in obj.
    >>> depth of(7, 7)
    0
    >>> depth_of(7, 2) is None
    True
    >>> depth_of([[5], 5], 5)
    2
    >>> depth_of([[5], 3], 3)
    1
    >>> depth_of([[5, [7, 3]], 1], 2) is None
    True
    '''
    if isinstance(obj, int): return None if obj != x else d
    for item in obj:
        #r = depth_of(item, x, d + 1)
        #if r is not None:
        #    return r
        if r := depth_of(item, x, d + 1) is not None:
            return r

def depth_of(obj: list | int, x: int, d = 0) -> int | None:
    '''Return the depth of the first occurrence
    of x or None if x is not in obj.'''
    if isinstance(obj, int):
        if obj == x:
            return 0
        return None
    
    for item in obj:
        d = depth_of(item, x)
        if d is not None:
            return d + 1
    return None

if __name__ == "__main__":
    x = [10, [20], [[30, 40], 50], 60]
    print(depth_of(x, 30))

