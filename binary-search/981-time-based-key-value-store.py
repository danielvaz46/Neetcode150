# LeetCode 981. Time Based Key-Value Store (NeetCode 150)
# https://leetcode.com/problems/time-based-key-value-store/
# Difficulty: Medium
# Pattern: binary-search
# Time: set O(1), get O(log n)  Space: O(n)  (n = entries stored for that key / in total)
# Insight:
#   - Why it works: set is called with strictly increasing timestamps (guaranteed), so appending
#     to a key's list keeps it sorted by timestamp with no sorting step. get wants the latest
#     entry at or before the query time, so `entries[i][0] <= timestamp` is True, ..., True,
#     False, ..., False. The answer is the last True. On True, record the value and look further
#     right (left = mid + 1). On False, look left (right = mid - 1).
#   - Vs the naive approach: scanning a key's entries on every get is O(n). Binary search over
#     the already-sorted list is O(log n), and set stays O(1).
#   - `<=` (not `<`) so an entry set at exactly the queried timestamp is returned.
#   - result starts as "", which is what get returns for an unknown key, or when every entry is
#     newer than the timestamp.
#   - The `.get(key, [])` in get matters: indexing a defaultdict with a missing key creates and
#     stores an empty list for it. `.get` reads without adding anything.
#   - Storing (timestamp, value) tuples keeps each pair together, and entries[mid][0] is the
#     timestamp.
#   - [PYTHONIC] defaultdict(list) removes the "if key not in dict: dict[key] = []" check in set.
#   - [PYTHONIC] left, right = 0, len(entries) - 1 sets both bounds in one line.
#   - [BUILT-IN] Alternative: bisect_right returns the index just past the last entry with
#     timestamp <= the query, so the answer is the entry before it (key needs Python 3.10+):
#         i = bisect_right(entries, timestamp, key=lambda e: e[0])
#         return entries[i - 1][1] if i else ""
#     (from bisect import bisect_right)
#     Without `key`, keep a separate list of timestamps per key and bisect that instead.
# Interview Q&A:
#   Q: What are the complexities?
#   A: set is O(1). get is O(log n) for the n entries of that key. Space is O(total entries).
#   Q: Why doesn't the list need sorting?
#   A: Timestamps passed to set are strictly increasing, so appending keeps the order.
#   Q: Why record the value and go right when the timestamp is <= the query?
#   A: That entry is valid, but a later one might also be <= the query. Keep it as the best so
#      far and look right for a newer one.
#   Q: What if set can be called with timestamps out of order?
#   A: Insert with bisect.insort (O(n) per insert because of the shifting), or append and sort
#      lazily before the next get. A balanced tree or sorted container gives O(log n) for both.
#   Q: Why not a dict from timestamp to value?
#   A: A get may ask for a timestamp that was never set, and it needs the nearest earlier one.
#      That is a floor lookup, which a hash map can't do.
#   Q: What does a missing key or too-early timestamp return?
#   A: An empty string, since result is never updated.
#   Q: Which similar problems use this idea?
#   A: Snapshot Array (1146) looks up the latest value at or before a snapshot id the same way.

from collections import defaultdict

class TimeMap:
    def __init__(self):
        self.entries_by_key = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.entries_by_key[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        entries = self.entries_by_key.get(key, []) # default empty list needed, else an empty list gets created for a key that does not exist
        left, right = 0, len(entries) - 1
        result = ""

        while left <= right:
            mid = (left + right) // 2
            if entries[mid][0] <= timestamp:
                result = entries[mid][1]
                left = mid + 1
            else:
                right = mid - 1

        return result
