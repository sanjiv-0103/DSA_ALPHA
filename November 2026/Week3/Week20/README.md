
# November DSA — Day 20

| Detail | Description |
|---|---|
| Topic | Binary Search, Lower Bound, Upper Bound and Boundary Finding |
| Problems Covered | 1 Primary + 4 Variants |
| Total Approaches | 10 (Brute Force + Optimized) |

## Complexity and Approach Comparison

| # | Problem | Brute-force Approach | Brute Time | Brute Space | Optimized Approach | Optimized Time | Optimized Space |
|---|---|---|---|---|---|---|---|
| Primary | Search Insert Position (LC 35) | Linear search: Find first index where `nums[i]>=target`; otherwise return array length | `O(n)` | `O(1)` | Lower-bound binary search: Find first index with value `>=target` and return `lo` | `O(log n)` | `O(1)` |
| Variant 1 | Ceiling in Sorted Array | Linear scan: Return first value `>=target`, or `-1` if none exists | `O(n)` | `O(1)` | Binary search: Find lower-bound index and return its value if valid | `O(log n)` | `O(1)` |
| Variant 2 | Count Occurrences in Sorted Array | Linear counting: Traverse array and count elements equal to target | `O(n)` | `O(1)` | Two binary searches: Find lower bound and upper bound; return their difference | `O(log n)` | `O(1)` |
| Variant 3 | Find First and Last Position (LC 34) | Linear scan: Track first and last indices where target appears | `O(n)` | `O(1)` | Two binary searches: First index = lower bound; last index = upper bound − 1 | `O(log n)` | `O(1)` |
| Variant 4 | Search in a 2D Matrix (LC 74) | Nested loops: Check every element row by row until target is found | `O(m*n)` | `O(1)` | Binary search on virtual flattened matrix using `mid//n` and `mid%n` | `O(log(m*n))` | `O(1)` |

## Key Differences

| Problem | Main Logic | Return Value |
|---|---|---|
| Search Insert Position | Find first index where `nums[i]>=target` | Insertion index |
| Ceiling in Sorted Array | Find smallest existing value `>=target` | Ceiling value or `-1` |
| Count Occurrences | `upperBound-lowerBound` | Number of occurrences |
| Find First and Last Position | `first=lowerBound`, `last=upperBound-1` | `[first,last]` or `[-1,-1]` |
| Search in a 2D Matrix | Binary search using row=`mid//n` and column=`mid%n` | `True` or `False` |
