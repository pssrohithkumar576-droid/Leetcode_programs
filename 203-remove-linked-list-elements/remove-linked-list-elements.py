# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        while head != None and head.val == val:
            head = head.next
        temp = head
        while temp != None:
            if temp.next != None and temp.next.val == val:
                temp.next = temp.next.next # Paste the address of node after deleted
            else:
                temp = temp.next
        return head