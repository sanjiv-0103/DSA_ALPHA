def compare(headA,headB):
    p=headA
    q=headB
    while p and q:
        if p.val>q.val:
            return 1
        if p.val<q.val:
            return -1
        p=p.next
        q=q.next
    if p:
        return 1
    if q:
        return -1
    return 0