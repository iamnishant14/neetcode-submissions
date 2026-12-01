# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def merge(self,first: ListNode,second: ListNode):
        if not first and not second:
            return None 
        if not first:
            return second
        if not second:
            return first
        dummy = ListNode(-1)
        trav = dummy
        while first and second:
            if first.val < second.val:
                trav.next = first
                trav = trav.next
                first = first.next
            elif first.val > second.val:
                trav.next = second
                trav = trav.next
                second = second.next
            else:
                trav.next = first
                trav = trav.next
                first = first.next
        if first:
            trav.next = first
        if second:
            trav.next = second
        newHead = dummy.next
        dummy.next = None
        del dummy
        return newHead
        
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists)==0:
            return None
        if len(lists)==1:
            return lists[0]
        mergedList = lists
        while len(mergedList) > 1:
            temp = []
            for i in range(0, len(mergedList), 2):
                first = mergedList[i]
                second = mergedList[i + 1] if i + 1 < len(mergedList) else None
                temp.append(self.merge(first, second))
            mergedList = temp
        return mergedList[0]