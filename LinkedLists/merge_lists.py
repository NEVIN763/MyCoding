class Solution:
    def mergeTwoLists(Self,L1,L2):
        dummy=ListNode(0)
        temp=dummy

        while L1!=None and L2!=None:
            if L1.val<=L2.val:
                temp.next=L1
                L1=L1.next
            else:
                temp.next=L2
                L2=L2.next

            temp=temp.next  
        
        if L1!=None:
            temp.next=L1
        else:
            temp.next=L2
        
        return dummy.next
