def knapsack(n, W, wt, val):
    dp = [[0 for j in range(W + 1)] for i in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, W + 1):
            if wt[i - 1] <= j:
                dp[i][j] = max(
                    val[i - 1] + dp[i - 1][j - wt[i - 1]],
                    dp[i - 1][j]
                )
            else:
                dp[i][j] = dp[i - 1][j]

    return dp[n][W]


def main():
    n = int(input("Enter number of items: "))
    wt = list(map(int, input("Enter weights: ").split()))
    val = list(map(int, input("Enter values: ").split()))
    W = int(input("Enter capacity: "))

    print("Maximum value =", knapsack(n, W, wt, val))


if __name__ == "__main__":
    main()
