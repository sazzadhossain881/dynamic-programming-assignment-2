import sys
from collections import defaultdict

def min_cost_maze_debug(n, m, T, weight, jump_cost):
    INF = sys.maxsize
    diagonal_cells = defaultdict(list)
    for i in range(n):
        for j in range(m):
            diagonal_cells[i+j].append((i,j))
    
    dp = [[[INF]*m for _ in range(n)] for _ in range(T+1)]
    dp[0][0][0] = 0
    
    for t in range(T):
        for i in range(n):
            for j in range(m):
                if dp[t][i][j] == INF:
                    continue
                cur_cost = dp[t][i][j]
                
                new_cost = cur_cost + weight[i][j]
                if new_cost < dp[t+1][i][j]:
                    print(f"Stay at ({i},{j}): {cur_cost}+{weight[i][j]}={new_cost}")
                    dp[t+1][i][j] = new_cost
                
                for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                    ni, nj = i+dx, j+dy
                    if 0 <= ni < n and 0 <= nj < m:
                        new_cost = cur_cost + weight[ni][nj]
                        if new_cost < dp[t+1][ni][nj]:
                            print(f"Move from ({i},{j}) to ({ni},{nj}): {cur_cost}+{weight[ni][nj]}={new_cost}")
                            dp[t+1][ni][nj] = new_cost
                
                for ni, nj in diagonal_cells[i+j]:
                    if (ni,nj) != (i,j):
                        new_cost = cur_cost + jump_cost + weight[ni][nj]
                        if new_cost < dp[t+1][ni][nj]:
                            print(f"Jump from ({i},{j}) to ({ni},{nj}): {cur_cost}+{jump_cost}+{weight[ni][nj]}={new_cost}")
                            dp[t+1][ni][nj] = new_cost
    
    for t in range(T):
        if dp[t][n-1][m-1] != INF:
            remaining = T - t
            cost = dp[t][n-1][m-1] + remaining * weight[n-1][m-1]
            dp[T][n-1][m-1] = min(dp[T][n-1][m-1], cost)
    
    res = dp[T][n-1][m-1]
    print(f"\nDP[{T}][{n-1}][{m-1}] = {res}")
    return res if res != INF else -1

n, m, T = 3, 3, 5
weight = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
jump_cost = 3

print("Minimum total cost:", min_cost_maze_debug(n,m,T,weight,jump_cost))
