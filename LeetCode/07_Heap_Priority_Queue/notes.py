# ============================================================
# TOPIC: Heap / Priority Queue
# ============================================================
# KEY PATTERNS:
#   - Min-heap: heapq (default in Python)
#   - Max-heap: negate values (-val)
#   - Top-K: maintain heap of size K
#   - K-way merge: push (val, list_idx, elem_idx)
#
# USEFUL: heapq.heappush, heapq.heappop, heapq.nlargest/nsmallest
# TIME: O(log n) push/pop, O(n) heapify
# ============================================================

import heapq

# --- TEMPLATE: Kth Largest Element ---
def find_kth_largest(nums, k):
    # min-heap of size k; top is kth largest
    heap = nums[:k]
    heapq.heapify(heap)
    for n in nums[k:]:
        if n > heap[0]:
            heapq.heapreplace(heap, n)
    return heap[0]


# --- TEMPLATE: Top K Frequent Elements ---
def top_k_frequent(nums, k):
    from collections import Counter
    count = Counter(nums)
    # nlargest uses a heap internally
    return heapq.nlargest(k, count, key=count.get)


# --- TEMPLATE: Merge K Sorted Lists ---
def merge_k_lists(lists):
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))

    dummy_val = type('', (), {'next': None})()
    curr = dummy_val
    while heap:
        val, i, node = heapq.heappop(heap)
        curr.next = node
        curr = curr.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy_val.next


# --- TEMPLATE: Task Scheduler (Greedy + Heap) ---
def least_interval(tasks, n):
    from collections import Counter
    counts = list(Counter(tasks).values())
    max_heap = [-c for c in counts]
    heapq.heapify(max_heap)
    time = 0
    queue = deque()  # (count, available_at)
    from collections import deque
    while max_heap or queue:
        time += 1
        if max_heap:
            cnt = 1 + heapq.heappop(max_heap)
            if cnt:
                queue.append((cnt, time + n))
        if queue and queue[0][1] == time:
            heapq.heappush(max_heap, queue.popleft()[0])
    return time


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Last Stone Weight (LC 1046)
#   - Kth Largest Element in a Stream (LC 703)
#
# Medium:
#   - Kth Largest Element in an Array (LC 215)
#   - Top K Frequent Elements (LC 347)
#   - Find Median from Data Stream (LC 295) — two heaps
#   - Task Scheduler (LC 621)
#
# Hard:
#   - Merge K Sorted Lists (LC 23)
#   - IPO (LC 502)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
