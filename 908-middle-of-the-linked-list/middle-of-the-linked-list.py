# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        # Tortoise & Hare Approach
        slow = fast = head
        while fast != None and fast.next != None:
            slow = slow.next  # slow moves 1 step
            fast = fast.next.next # fast moves 2 steps
        return slow 