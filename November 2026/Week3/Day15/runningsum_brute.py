def runningSum(head):
    count=0
    curr=head
    while curr:
        count+=1
        curr=curr.next
    for pos in range(count-1,-1,-1):
        curr=head
        total=0
        for i in range(pos+1):
            total+=curr.val
            if i<pos:
                curr=curr.next
        curr.val=total
    return head