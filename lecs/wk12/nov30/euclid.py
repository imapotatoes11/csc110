def gcd_brute(a: int, b: int) -> int:
    """Return gcd(a, b).
    
    Preconditions: a > 0 and b > 0
    """
    
    #for i in range(1, max(a, b)):
    #    if a // i == a / i and b // i == b / i:
    #        return i
    for d in range(min(a, b), 0, -1):
        if a % d == 0 and b % d == 0:
            return d


# Lemma: for all integers a, b, c, x, y:
#    if a | b and a | c, then a | (xb + yc)
# e.g. 3 | 12 and 3 | 21, so 3 divides 2*12-5*21=-81 = 3(-27)

def gcd_euclid(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a

# recursive version
def gcd_euclid_rec(a: int, b: int) -> int:
    if b == 0:
        return a
    return gcd_euclid_rec(b, a % b)


"""
Euclid's algorithm proof

Plan: show that (a, b) and (b, r) have exactly the same common divisors. Then they have the same largest one.

1) Let d be a positive integer with d | a and d | b. Then r = a * qb = 1a + (-q)b, so d | r by the Lemma.
     Hence d divides both b and r
2) Let d be a positive integer with d | b and d | r. Then a = qb + r = qb + 1r, so d | a by the Lemma.
      Hence d divides both a and b.

So the set of common divisors of a and b equals the set of common divisors of b and r

Two equal sets have the same greatest element, so gcd(a, b) = gcd(b, r)
"""

if __name__ == "__main__":
    print(gcd_brute(5, 6))