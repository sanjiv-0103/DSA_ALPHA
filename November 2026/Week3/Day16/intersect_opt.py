def intersect(headA,headB):
    p=headA
    q=headB
    while p!=q:
        p=p.next if p else headB
        q=q.next if q else headA
    return p