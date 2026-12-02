# 16 Core Algorithmic Patterns Taxonomy

Every solution in this repository is organised around one of these sixteen cross-cutting patterns. Each entry lists representative problems to start with; the full topic-by-topic roadmap lives in the [README](./README.md).

1. **Two Pointers & Sliding Window** — converging pointers over sorted data, or a window that maintains an invariant while it expands and contracts.
   → [1. Two Sum](./0001-0100/1-two-sum) · [42. Trapping Rain Water](./0001-0100/42-trapping-rain-water) · [167. Two Sum II](./0101-0200/167-two-sum-ii-input-array-is-sorted)
2. **Fast & Slow Pointers (Cycle Detection)** — two pointers at different speeds to detect cycles, find midpoints, or locate an entry point without extra space.
   → [148. Sort List](./0101-0200/148-sort-list) · [287. Find the Duplicate Number](./0201-0300/287-find-the-duplicate-number)
3. **Merge Intervals** — sort by start, then sweep while comparing each interval's start against the running end.
   → [56. Merge Intervals](./0001-0100/56-merge-intervals) · [435. Non-overlapping Intervals](./0401-0500/435-non-overlapping-intervals)
4. **Monotonic Stack & Deque** — keep candidates in monotonic order so each element is pushed and popped at most once.
   → [84. Largest Rectangle in Histogram](./0001-0100/84-largest-rectangle-in-histogram) · [239. Sliding Window Maximum](./0201-0300/239-sliding-window-maximum)
5. **Tree DFS & BFS Traversals** — recursive pre/in/post-order passes, or level-order queues for depth-wise answers.
   → [94. Binary Tree Inorder Traversal](./0001-0100/94-binary-tree-inorder-traversal) · [102. Level Order Traversal](./0101-0200/102-binary-tree-level-order-traversal) · [199. Right Side View](./0101-0200/199-binary-tree-right-side-view)
6. **Graph Topological Sort & DSU** — ordering under dependency constraints, or union-find for connectivity and cycle detection.
   → [207. Course Schedule](./0201-0300/207-course-schedule) · [547. Number of Provinces](./0501-0600/547-number-of-provinces) · [684. Redundant Connection](./0601-0700/684-redundant-connection)
7. **Dynamic Programming (State Compression)** — define the state, the transition, and the base case, then compress dimensions you no longer read.
   → [322. Coin Change](./0301-0400/322-coin-change) · [300. Longest Increasing Subsequence](./0201-0300/300-longest-increasing-subsequence) · [1143. Longest Common Subsequence](./1001-above/1143-longest-common-subsequence)
8. **Backtracking & Branch Pruning** — choose, explore, un-choose, and cut branches that cannot lead to a valid answer.
   → [51. N-Queens](./0001-0100/51-n-queens) · [40. Combination Sum II](./0001-0100/40-combination-sum-ii) · [37. Sudoku Solver](./0001-0100/37-sudoku-solver)
9. **Binary Search on Sorted & Rotated Arrays** — halve the search space by exploiting order, including rotated pivots and answer-space search.
   → [704. Binary Search](./0701-0800/704-binary-search) · [33. Search in Rotated Sorted Array](./0001-0100/33-search-in-rotated-sorted-array)
10. **Heaps & Top-K Selection** — a bounded heap or quickselect keeps only the k elements that matter.
    → [215. Kth Largest Element](./0201-0300/215-kth-largest-element-in-an-array) · [347. Top K Frequent Elements](./0301-0400/347-top-k-frequent-elements) · [23. Merge k Sorted Lists](./0001-0100/23-merge-k-sorted-lists)
11. **Trie & Prefix Search** — a character-indexed tree answers prefix queries in O(L) and shares work across words.
    → [208. Implement Trie](./0201-0300/208-implement-trie-prefix-tree) · [211. Add and Search Words](./0201-0300/211-design-add-and-search-words-data-structure)
12. **Greedy Scan & Kadane's Algorithm** — commit to the locally optimal choice and prove the running state never needs to look back.
    → [53. Maximum Subarray](./0001-0100/53-maximum-subarray) · [55. Jump Game](./0001-0100/55-jump-game)
13. **Prefix Sums & Difference Arrays** — precompute cumulative state so range queries and range updates become O(1).
    → [303. Range Sum Query Immutable](./0301-0400/303-range-sum-query-immutable) · [560. Subarray Sum Equals K](./0501-0600/560-subarray-sum-equals-k) · [370. Range Addition](./0301-0400/370-range-addition)
14. **Grid Traversal (BFS/DFS on Matrices)** — treat cells as nodes and four-directional moves as edges, in place when possible.
    → [200. Number of Islands](./0101-0200/200-number-of-islands) · [130. Surrounded Regions](./0101-0200/130-surrounded-regions) · [695. Max Area of Island](./0601-0700/695-max-area-of-island)
15. **Design Data Structures (Hash + Linked List)** — combine a map for O(1) lookup with a list for O(1) eviction or ordering.
    → [146. LRU Cache](./0101-0200/146-lru-cache) · [155. Min Stack](./0101-0200/155-min-stack)
16. **Bit Manipulation & XOR** — exploit word-level parallelism, XOR cancellation, and bit counting instead of per-element work.
    → [136. Single Number](./0101-0200/136-single-number) · [137. Single Number II](./0101-0200/137-single-number-ii) · [191. Number of 1 Bits](./0101-0200/191-number-of-1-bits)

These sixteen are cross-cutting families, not an exhaustive labelling: every problem is additionally filed under its own LeetCode topic in the README roadmap.
