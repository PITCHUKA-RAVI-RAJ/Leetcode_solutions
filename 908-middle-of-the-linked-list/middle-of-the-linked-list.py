# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        temp=head
        count=0
        while temp:
            count+=1
            temp=temp.next
        curr=head
        for i in range(count//2):
            curr=curr.next
        return curr
        