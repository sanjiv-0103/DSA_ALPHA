def dec(head):
    total=0
    curr=head
    while curr:
        total=total*2+curr.val
        curr=curr.next
    return total