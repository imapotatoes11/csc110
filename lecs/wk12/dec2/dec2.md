saying f(n) is O(g(n)) means:
∃c > 0, ∃n_0, ∀n>=n_0: f(n) <= c * g(n)
- Loosely means "f eventually behaves like g"

```
def max(lst):
    m = lst[0]
    i = 1
    while i < len(lst):
        if m < lst[i]:
            m = lst[i]
        i += 1
    return m
```

-> f(n) = 3n+3
-> O(n)


small ~~theta~~ o?: upper bound (small o??)
big omega: lower bound
big theta: both ("tight bound"). e.g. merge sort is Θn log n)

