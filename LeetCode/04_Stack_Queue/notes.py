# ============================================================
# TOPIC: Stack & Queue
# ============================================================
# KEY PATTERNS:
#   - Stack: LIFO — use list, push=append, pop=pop
#   - Queue: FIFO — use collections.deque
#   - Monotonic Stack: maintain increasing/decreasing order
#   - Min Stack: track min alongside regular stack
#
# USEFUL: collections.deque, heapq for priority queue
# ============================================================

from collections import deque

# --- TEMPLATE: Valid Parentheses ---
def is_valid(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    for c in s:
        if c in mapping:
            if not stack or stack[-1] != mapping[c]:
                return False
            stack.pop()
        else:
            stack.append(c)
    return not stack


# --- TEMPLATE: Min Stack ---
class MinStack:
    def __init__(self):
        self.stack = []      # (val, current_min)

    def push(self, val):
        cur_min = min(val, self.stack[-1][1]) if self.stack else val
        self.stack.append((val, cur_min))

    def pop(self):
        self.stack.pop()

    def top(self):
        return self.stack[-1][0]

    def get_min(self):
        return self.stack[-1][1]


# --- TEMPLATE: Queue using Two Stacks ---
class MyQueue:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x):
        self.in_stack.append(x)

    def pop(self):
        self._transfer()
        return self.out_stack.pop()

    def peek(self):
        self._transfer()
        return self.out_stack[-1]

    def _transfer(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Valid Parentheses (LC 20)
#   - Implement Queue using Stacks (LC 232)
#   - Baseball Game (LC 682)
#
# Medium:
#   - Min Stack (LC 155)
#   - Daily Temperatures (LC 739)
#   - Decode String (LC 394)
#   - Evaluate Reverse Polish Notation (LC 150)
#
# Hard:
#   - Largest Rectangle in Histogram (LC 84)
#   - Sliding Window Maximum (LC 239)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
