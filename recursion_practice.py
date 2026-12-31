from functools import cache
import timeit

def fibonacci(n):
    # Base cases
    if n == 0:
        return 0

    if n == 1:
        return 1

    # Recursive case
    return fibonacci(n - 1) + fibonacci(n - 2)


@cache
def fibonacci_cached(n):
    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci_cached(n - 1) + fibonacci_cached(n - 2)

print("Memoized Fibonacci:", fibonacci_cached(6))

n = 30

naive_time = timeit.timeit(
    lambda: fibonacci(n),
    number=1
)

def run_cached():
    fibonacci_cached.cache_clear()
    return fibonacci_cached(n)

cached_time = timeit.timeit(
    run_cached,
    number=1
)

print("\nPerformance Comparison")
print("Naive Fibonacci:", naive_time, "seconds")
print("Memoized Fibonacci:", cached_time, "seconds")