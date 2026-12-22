# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        if head is None:
            return head
        len=0
        temp=head
        while temp:
            len+=1
            temp=temp.next
        temp=head
        n=len-n
        temp_count=0
        if n==0:
            return head.next
        while temp_count<n-1:
            temp_count+=1
            temp=temp.next
        # if len==1:
        #     return None
        temp.next=temp.next.next
        return head