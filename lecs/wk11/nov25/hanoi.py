# base, target, aux
# n = 0, move directly from base to target then return
# recursively move n - 1 disks from base to aux
# move n to target
# move n - 1 from aux to target

def hanoi(n: int, source: str, target: str, spare: str) -> list[str]:
    """Return a list of moves that transfer n disks from <source> to <target>, using the <spare> peg.

    Preconditions:
        - n >= 0
        - source, target, spare are either 'A', 'B', or 'C'

    Postconditions:
        - each move is a string like "A -> C"

    """
    if n == 0:
        #return [f"{source} -> {target}"]
        return []
    
    # move n-1 from base to aux
    out = []
    out += hanoi(n - 1, source, spare, target)

    # move n to target
    out.append(f"{source} -> {target}")

    # move n - 1 from aux to target
    out += hanoi(n - 1, spare, target, source)

    return out

def hanoi_prof(n: int, source: str, target: str, spare: str) -> list[str]:
    if n == 0:
        return []
    return hanoi(n - 1, source, spare, target) + \
        [source + '->' + target] + \
        hanoi(n - 1, spare, target, source)

if __name__ == "__main__":
    print(hanoi(3, "a", "b", "c"))
