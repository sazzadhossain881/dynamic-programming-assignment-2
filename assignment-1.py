from collections import Counter

def min_cost_palindrome_k(s, k, ins_cost, del_cost, rep_cost):
    n = len(s)
    dp = [[0]*n for _ in range(n)]
    
    for length in range(2, n+1):
        for i in range(n-length+1):
            j = i+length-1
            if s[i] == s[j]:
                dp[i][j] = dp[i+1][j-1]
            else:
                dp[i][j] = min(
                    dp[i+1][j-1] + rep_cost,
                    dp[i][j-1] + ins_cost,
                    dp[i+1][j] + ins_cost
                )
    
    freq = Counter(s)
    cost_freq = 0
    for c in freq:
        r = freq[c] % k
        if r != 0:
            cost_freq += min(r * del_cost, (k-r) * ins_cost)
    
    return dp[0][n-1] + cost_freq

test_cases = [
    ("abca", 2, 1, 1, 1),
    ("xyzxyz", 3, 2, 3, 1)
]

for s, k, ins_cost, del_cost, rep_cost in test_cases:
    result = min_cost_palindrome_k(s, k, ins_cost, del_cost, rep_cost)
    print(result)
