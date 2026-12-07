# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        '''
        Goal: Reorder linked list in this order [0, n-1, 1, n-2, 2, n-3, (Back and forth from front/end)

        Brute force:
        If we could make a new linked list, just read this one put into an array, then sort array and create a linked list based on sorted array

        valid bf:
        search linked list,
        make a copy, then reverse the copy, and do a merge with reverse section and orignal order section

        optimize this:
        1. Search orignal linked list and find dividing point bewteen reg & reverse
        2. Reverse the second half and split it from orignal linked list
        3. Simple merge between the two linked list, added back and forth starting with orignal linkedlist 

        head=[2,4,6,8]
        s 0, f 1
        s 1, f 3
        '''
        if head.next is None:
            return

        # 1. find cutoff

        slow_p = head
        fast_p = head.next

        while fast_p.next != None and fast_p.next.next != None:
            fast_p = fast_p.next.next
            slow_p = slow_p.next
        rev_p = slow_p.next
        slow_p.next = None


        # [2,4] [6,8]
        # c = 6
        # t = 8
        # 6 -> none
        # prev = 6


        # 2. Reverse
        prev = None
        cur = rev_p
        while cur != None:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp

        # 3. merge 

        og = head
        dummy = ListNode()
        cur = dummy
        # [none, cur]
        # [2,4,6] [ 10,8]
        # p = 10, og = 2
        # d.next = 2
        # d = 2
        # og = 4

        # [2,10 ]

        # [6] [8]
        # [2,10,4]
        # []

        # prev should be None
        count = 0
        while prev != None and og != None:
            if count % 2 == 0:
                cur.next = og
                cur = cur.next
                og = og.next
            else: # rev turn
                cur.next = prev
                cur = cur.next
                prev = prev.next
            count += 1

        if og != None:
            cur.next = og
        if prev != None:
            cur.next = prev

        head = dummy.next
            




        