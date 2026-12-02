def evenodd(head):
    evenH=evenT=None
    oddH=oddT=None
    curr=head
    while curr:
        nxt=curr.next
        curr.next=None
        if curr.val%2==0:
            if not evenH:
                evenH=curr
            else:
                evenT.next=curr
            evenT=curr
        else:
            if not oddH:
                oddH=curr
            else:
                oddT.next=curr
            oddT=curr
        curr=nxt
    if not evenH:
        return oddH
    evenT.next=oddH
    return evenH