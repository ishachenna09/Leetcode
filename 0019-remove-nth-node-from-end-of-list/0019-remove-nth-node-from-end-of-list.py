# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        current = head
        length =0
        
        while current :
            current = current.next
            length+=1
        print(length)   

        if length == 1:
            return None

        position = length - n    
        currentPosition = 1
        current = head
        if position == 0:
            head = current.next
            current = head
            return head
        while current :
            if currentPosition == position :
                break
            else:    
                current = current.next
                currentPosition +=1 
        if  current.next.next is not None:        
            current.next=current.next.next 
        else:
            current.next = None           
        return head   

       