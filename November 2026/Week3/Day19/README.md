
# November DSA — Day 19

| Detail | Description |
|---|---|
| Topic | Binary Search on Monotonic Conditions |
| Problems Covered | 1 Primary + 2 Variants |
| Total Approaches | 6 (Brute Force + Optimized) |

## Complexity and Approach Comparison

| # | Problem | Brute-force Approach | Brute Time | Brute Space | Optimized Approach | Optimized Time | Optimized Space |
|---|---|---|---|---|---|---|---|
| Primary | First Bad Version (LC 278) | Linear search: Check versions from 1 to n and return the first version where `isBadVersion(i)` is True | `O(n)` | `O(1)` | Binary search: Find the first bad version by keeping `mid` when the condition is True | `O(log n)` | `O(1)` |
| Variant 1 | Last Good Version | Linear search: Check versions sequentially and return the version before the first bad version | `O(n)` | `O(1)` | Binary search: Find the first bad boundary and return the previous version | `O(log n)` | `O(1)` |
| Variant 2 | Find Smallest Letter Greater Than Target (LC 744) | Linear search: Return the first letter strictly greater than target, or the first letter if none exists | `O(n)` | `O(1)` | Binary search: Find the first letter greater than target using `lo` and `hi`, with modulo for wraparound | `O(log n)` | `O(1)` |
