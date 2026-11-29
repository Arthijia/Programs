# Fibonacci: slow recursion vs fast dynamic programming

def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)

def fib_dp(n):
    dp = [0, 1]
    for i in range(2, n + 1):
        dp.append(dp[i - 1] + dp[i - 2])
    return dp[n]

print(fib_recursive(10))  # expect 55
print(fib_dp(10))         # expect 55
print(fib_dp(50))         # expect 12586269025