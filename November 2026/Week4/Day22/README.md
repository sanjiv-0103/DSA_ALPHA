
# November DSA — Day 22

| Detail | Description |
|---|---|
| Topic | Binary Search on Answer (Integer Square Root) |
| Problems Covered | 1 Primary + 2 Variants |

## Complexity and Approach Comparison

| # | Problem | Brute-force Approach | Brute Time | Brute Space | Optimized Approach | Optimized Time | Optimized Space |
|---|---|---|---|---|---|---|---|
| Primary | Sqrt(x) (LC 69) | Linear checking: Increment `i` while `i*i<=x`, then return `i-1` | `O(√x)` | `O(1)` | Binary search: Find the largest integer `mid` satisfying `mid*mid<=x` | `O(log(x+1))` | `O(1)` |
| Variant 1 | Valid Perfect Square (LC 367) | Linear checking: Test successive integers until `i*i==num` or `i*i>num` | `O(√num)` | `O(1)` | Binary search: Return True if `mid*mid==num`, otherwise adjust search boundaries | `O(log num)` | `O(1)` |
| Variant 2 | Arranging Coins (LC 441) | Repeated subtraction: Subtract coins required for each row until insufficient coins remain | `O(√n)` | `O(1)` | Binary search: Find the largest `mid` satisfying `mid*(mid+1)//2<=n` | `O(log(n+1))` | `O(1)` |

## Key Differences

| Problem | Main Logic | Return Value |
|---|---|---|
| Sqrt(x) | Find maximum integer whose square is `<=x` | Integer square root |
| Valid Perfect Square | Check whether an integer's square exactly equals `num` | `True` or `False` |
| Arranging Coins | Find maximum complete rows using `k*(k+1)//2<=n` | Number of complete rows |

## Pattern Recognition

| Pattern | Explanation |
|---|---|
| Binary Search on Answer | Search for a valid numerical answer instead of an array element |
| Monotonic Condition | If a candidate becomes too large, all larger candidates are also invalid |
| Maximum Valid Answer | Store `ans=mid` when the condition is satisfied, then search right |
| Search Left | Use `hi=mid-1` when the candidate is too large |
| Search Right | Use `lo=mid+1` when a larger valid answer may exist |
| Space Optimization | Use only `lo`, `hi`, `mid` and `ans` without extra storage |
