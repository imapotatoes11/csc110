def old_fib(n):
    if n <= 1:
        return 1
    return old_fib(n - 1) + old_fib(n - 2)

def fib(n, mem = {}):
    if n in mem: return mem[n]
    if n <= 1: return 1
    mem[n] = fib(n - 1, mem) + fib(n - 2, mem)
    return mem[n]
