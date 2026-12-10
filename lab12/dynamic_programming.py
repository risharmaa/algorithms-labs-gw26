"""Complete the two Lab 12 TODOs. Keep inputs unchanged."""


def floyd_warshall(weights):
    """Return all-pairs distances, or None if a negative cycle exists."""
    # TODO 1.2: implement the corresponding README pseudocode
    # raise NotImplementedError("Complete floyd_warshall")
    distance = [row[:] for row in weights]
    for k in range(0, len(distance)):
        for i in range(0, len(distance)):
            for j in range(0, len(distance)):
                candidate = distance[i][k] + distance[k][j]
                if candidate < distance[i][j]:
                    distance[i][j] = candidate
    if any(distance[v][v] < 0 for v in range(len(distance))):
        return None
    return distance


def edit_distance(a, b):
    """Return the minimum number of insertions, deletions, and substitutions."""
    # TODO 2.2: implement the corresponding README pseudocode
    # raise NotImplementedError("Complete edit_distance")
    m = len(a)
    n = len(b)
    dp = [[0 for y in range(n+1)] for x in range(m+1)]
    for i in range(0, m+1):
        dp[i][0] = i
    for j in range(0, n+1):
        dp[0][j] = j
    for i in range (1, m+1):
        for j in range(1, n+1):
            if a[i-1] == b[j-1]:
                cost = 0
            else:
                cost = 1
            dp[i][j] = min(dp[i-1][j] + 1, dp[i][j-1] + 1, dp[i-1][j-1] + cost)
    return dp[m][n]


if __name__ == "__main__":
    from lab_checks import check_dp

    raise SystemExit(check_dp(floyd_warshall, edit_distance))
