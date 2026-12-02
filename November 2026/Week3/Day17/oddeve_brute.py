def oddeve(head):
    if not head:
        return None
    count=0
    tail=head
    while tail:
        count+=1
        if not tail.next:
            break
        tail=tail.next
    for i in range(count//2):
        prev=head
        for j in range(i):
            prev=prev.next
        node=prev.next
        prev.next=node.next
        tail.next=node
        tail=node
        tail.next=None
    return head