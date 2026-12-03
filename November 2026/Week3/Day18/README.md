
# November DSA — Day 18

| Detail | Description |
|---|---|
| Topic | Binary Search |
| Problems Covered | 1 Primary + 4 Variants |
| Total Approaches | 10 (Brute Force + Optimized) |

## Complexity and Approach Comparison

| # | Problem | Brute-force Approach | Brute Time | Brute Space | Optimized Approach | Optimized Time | Optimized Space |
|---|---|---|---|---|---|---|---|
| Primary | Binary Search (LC 704) | Linear search: Check each element sequentially until target is found | `O(n)` | `O(1)` | Iterative binary search: Compare middle element and eliminate half the search range | `O(log n)` | `O(1)` |
| Variant 1 | Search Insert Position (LC 35) | Linear scan: Return first index where `nums[i]>=target`, otherwise array length | `O(n)` | `O(1)` | Binary search: Find first index where value is at least target; return `lo` | `O(log n)` | `O(1)` |
| Variant 2 | Binary Search (Recursive) | Recursive linear search: Check one element per recursive call | `O(n)` | `O(n)` | Recursive binary search: Calculate midpoint and recursively search the required half | `O(log n)` | `O(log n)` |
| Variant 3 | Guess Number Higher or Lower (LC 374) | Linear guessing: Try numbers from 1 to n until `guess(i)==0` | `O(n)` | `O(1)` | Binary search: Use `guess(mid)` to eliminate half of the possible numbers | `O(log n)` | `O(1)` |
| Variant 4 | First Bad Version (LC 278) | Linear checking: Check versions from 1 until `isBadVersion(i)` is True | `O(n)` | `O(1)` | Binary search: Find the first bad version by adjusting left and right boundaries | `O(log n)` | `O(1)` |
