
# November DSA — Day 16

## Complexity Summary

| # | Problem | Brute-force Approach | Brute Time | Brute Space | Optimized Approach | Optimized Time | Optimized Space |
|---|---|---|---|---|---|---|---|
| Primary | Intersection of Two Linked Lists (LC 160) | Nested pointer traversal | `O(m*n)` | `O(1)` | Two-pointer switching between lists | `O(m+n)` | `O(1)` |
| Variant 1 | Convert Binary Number in Linked List to Integer (LC 1290) | Repeated positional powers of 2 | `O(n²)` | `O(1)` | One-pass binary accumulation | `O(n)` | `O(1)` |
| Variant 2 | Compare Linked Lists | Recursive lexicographical comparison | `O(min(m,n)+1)` | `O(min(m,n)+1)` | Iterative simultaneous pointer comparison | `O(min(m,n)+1)` | `O(1)` |
