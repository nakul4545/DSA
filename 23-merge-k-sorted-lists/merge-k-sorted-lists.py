# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
from itertools import count

class Solution:
    def mergeKLists(
        self, lists: List[Optional[ListNode]]
    ) -> Optional[ListNode]:
        heap = []
        serial = count()

        for node in lists:
            if node is not None:
                heapq.heappush(heap, (node.val, next(serial), node))

        dummy = ListNode(0)
        tail = dummy

        while heap:
            _, _, node = heapq.heappop(heap)
            tail.next = node
            tail = node

            if node.next is not None:
                heapq.heappush(
                    heap, (node.next.val, next(serial), node.next)
                )

        tail.next = None
        return dummy.next

        