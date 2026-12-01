def runningSum(head):
    curr=head
    total=0
    while curr:
        total+=curr.val
        curr.val=total
        curr=curr.next
    return head