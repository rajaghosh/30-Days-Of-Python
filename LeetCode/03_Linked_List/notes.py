# ============================================================
# TOPIC: Linked List
# ============================================================
# KEY PATTERNS:
#   - Fast & Slow pointers (Floyd's cycle detection)
#   - Dummy head node to simplify edge cases
#   - Reverse in-place: prev, curr, next
#   - Merge two sorted lists
#
# TIME: O(n)  SPACE: O(1) for most in-place ops
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# --- TEMPLATE: Reverse Linked List ---
def reverse_list(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev, curr = curr, nxt
    return prev


# --- TEMPLATE: Detect Cycle (Floyd's) ---
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


# --- TEMPLATE: Find Middle ---
def find_middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


# --- TEMPLATE: Merge Two Sorted Lists ---
def merge_two_lists(l1, l2):
    dummy = ListNode()
    curr = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            curr.next, l1 = l1, l1.next
        else:
            curr.next, l2 = l2, l2.next
        curr = curr.next
    curr.next = l1 or l2
    return dummy.next


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Reverse Linked List (LC 206)
#   - Merge Two Sorted Lists (LC 21)
#   - Linked List Cycle (LC 141)
#   - Middle of the Linked List (LC 876)
#
# Medium:
#   - Add Two Numbers (LC 2)
#   - Remove Nth Node From End (LC 19)
#   - Reorder List (LC 143)
#   - LRU Cache (LC 146)
#
# Hard:
#   - Merge K Sorted Lists (LC 23)
#   - Reverse Nodes in k-Group (LC 25)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
