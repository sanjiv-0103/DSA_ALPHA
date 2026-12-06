
# November DSA — Day 23

| Detail | Description |
|---|---|
| Topic | Binary Search, Newton's Method and Bit Manipulation |
| Problems Covered | 1 Primary + 2 Variants |
| Total Approaches | 7 (Primary: 3, Variants: 2 each) |

## Complexity and Approach Comparison

| # | Problem | Brute-force Approach | Brute Time | Brute Space | Optimized Approach | Optimized Time | Optimized Space |
|---|---|---|---|---|---|---|---|
| Primary | Valid Perfect Square (LC 367) | Linear checking: Increment `i` and check whether `i*i==num` until the square exceeds `num` | `O(√num)` | `O(1)` | Binary search: Find an integer `mid` satisfying `mid*mid==num` | `O(log num)` | `O(1)` |
| Primary (Alternative) | Valid Perfect Square — Newton's Method | Linear square checking | `O(√num)` | `O(1)` | Newton's Method: Repeatedly improve estimate using `x=(x+num//x)//2` until `x*x<=num`, then check equality | `O(log num)` upper bound on iterations | `O(1)` |
| Variant 1 | Count Perfect Squares Less Than N | Linear enumeration: Increment `i` and count squares satisfying `i*i<n` | `O(√n)` | `O(1)` | Binary search: Find the largest integer `mid` satisfying `mid*mid<n` | `O(log n)` | `O(1)` |
| Variant 2 | Power of Two (LC 231) | Recursive division: Repeatedly divide `n` by 2 until reaching 1 or an invalid value | `O(log n)` | `O(log n)` | Bitwise checking: Return `n>0 and (n&(n-1))==0` | `O(1)` | `O(1)` |

## Key Differences

| Problem | Approach | Main Logic | Return Value |
|---|---|---|---|
| Valid Perfect Square | Brute Force | Check `i*i==num` sequentially | `True` or `False` |
| Valid Perfect Square | Binary Search | Compare `mid*mid` with `num` and eliminate half the search range | `True` or `False` |
| Valid Perfect Square | Newton's Method | Improve the square-root estimate until `x*x<=num`, then check equality | `True` or `False` |
| Count Perfect Squares | Brute Force | Count positive integers whose squares are strictly less than `n` | Integer count |
| Count Perfect Squares | Binary Search | Find the maximum integer `mid` satisfying `mid*mid<n` | Integer count |
| Power of Two | Recursion | Repeatedly divide by 2 and verify the result reaches 1 | `True` or `False` |
| Power of Two | Bitwise | Check that a positive integer has exactly one set bit | `True` or `False` |

## Pattern Recognition

| Pattern | Explanation |
|---|---|
| Linear Square Checking | Test candidate integers one by one |
| Binary Search on Answer | Search a monotonic range of possible numerical answers |
| Newton's Method | Repeatedly improve an approximate square-root estimate |
| Perfect Square Condition | `mid*mid==num` |
| Count Squares Condition | `mid*mid<n` |
| Newton Update | `x=(x+num//x)//2` |
| Recursive Division | Divide by 2 until reaching the base case |
| Bitwise Power Check | `n>0 and (n&(n-1))==0` |
| Constant Space | Iterative approaches use a fixed number of variables |
| Recursion Stack | Recursive Power of Two uses `O(log n)` auxiliary space |
