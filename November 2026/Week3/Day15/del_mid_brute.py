def delete(head):
    if not head or not head.next:
        return None
    count=0
    curr=head
    while curr:
        count+=1
        curr=curr.next
    curr=head
    for i in range(count//2-1):
        curr=curr.next
    curr.next=curr.next.next
    return head